"""Packets of two sizes, resync, block transfers and late replies, over a scripted link."""

from __future__ import annotations

import asyncio
from collections import deque
from typing import Any, Callable, Dict, List, Optional

import pytest

from omniuart.core.block_transfer import BlockTransfer
from omniuart.core.codec import CodecError, FrameCodec, decode_fields
from omniuart.core.models import FieldSpec, ProtocolSpec
from omniuart.core.multipart import MultipartTransfer, build_packets
from omniuart.core.session import ExchangeStatus, SerialSession
from omniuart.core.transfer import TransferState
from omniuart.core.transport import AsyncTransport

U8 = {"type": "uint8"}
CRC = {"algorithm": "crc16_modbus"}


def _spec(**extra: Any) -> ProtocolSpec:
    item = lambda n: {"name": "item", "type": "uint8", "fixed": n}  # noqa: E731
    read = lambda n, fields: {"id": 3, "safety": "read_only", "parameters": [item(n)], "response": {"id": 3, "timeout_ms": 60, "fields": fields}}  # noqa: E731
    write = lambda n, params: {"id": 4, "parameters": [item(n), *params], "response": {"id": 4, "timeout_ms": 60, "fields": []}}  # noqa: E731
    packet = [{"name": "packet", "type": "bytes"}]
    head, number = {"name": "total_length", "type": "uint16"}, {"name": "packet_number", **U8}
    data, crc = {"name": "data", "type": "bytes"}, {"name": "running_crc", "type": "uint16"}
    return ProtocolSpec.model_validate({
        "metadata": {"name": "Items", "version": "1.0.0"},
        "serial_config": {"baudrate": 9600},
        "framing": {"type": "binary", "header": [0x5A], "length": {"type": "uint8", "includes": "length_to_end"}, "command_id": {"type": "uint8"}, "integrity": CRC},
        "error_replies": [{"id": 0x15, "name": "REFUSED"}],
        "telemetry": [{"name": "beat", "id": 9, "fields": []}],
        "commands": [
            {"name": "get_a", **read(1, [{"name": "value", **U8}])},
            {"name": "get_b", **read(2, [{"name": "value", **U8}])},
            {"name": "get_big", **read(3, packet)},
            {"name": "set_big", **write(3, packet)},
            {"name": "set_image", **write(4, [{"name": "offset", "type": "uint32"}, {"name": "data", "type": "bytes", "length": 8}])},
            {"name": "get_log_size", **read(5, [{"name": "size", "type": "uint16"}])},
            {"name": "get_log", **read(6, [{"name": "data", "type": "bytes"}])},
        ],
        "multipart": [{
            "name": "big", "max_data_first_packet": 4, "max_data_per_packet": 6, "resync": True, "message_crc": CRC,
            "write": {"commands": ["set_big"], "first": [number, head, data], "next": [number, data]},
            "read": {"commands": ["get_big"], "first": [number, head, data, crc], "next": [number, data, crc]},
        }],
        "block_transfers": [
            {"name": "image", "direction": "write", "command": "set_image", "block_size": 8, "pad": 255, "retries": 1},
            {"name": "log", "direction": "read", "command": "get_log", "size_command": "get_log_size"},
        ],
        **extra,
    })


SPEC = _spec()


class Link(AsyncTransport):
    """A device in one function: ``(command id, item, payload) -> [(delay, reply id, payload), ...]``."""

    def __init__(self, device: Callable[[int, int, bytes], List[Any]]) -> None:
        self.device, self.codec, self.log = device, FrameCodec(SPEC), []  # type: ignore[var-annotated]
        self.rx: "deque[tuple[float, bytes]]" = deque()
        self._open = False

    async def open(self) -> None:
        self._open = True

    async def close(self) -> None:
        self._open = False

    @property
    def is_open(self) -> bool:
        return self._open

    async def set_pin_state(self, pin: str, state: bool) -> None:
        pass

    async def write(self, data: bytes) -> int:
        now = asyncio.get_running_loop().time()
        cid, item, payload = data[2], data[3], data[4:-2]
        self.log.append((cid, item, payload))
        for delay, rid, body in self.device(cid, item, payload):
            self.rx.append((now + delay, frame(rid, body)))
        return len(data)

    async def read(self, size: int = 1, timeout_ms: Optional[int] = 1000) -> bytes:
        loop = asyncio.get_running_loop()
        end = loop.time() + (timeout_ms or 0) / 1000
        while True:
            if self.rx and self.rx[0][0] <= loop.time():
                due, body = self.rx.popleft()
                if len(body) > size:
                    self.rx.appendleft((due, body[size:]))
                return body[:size]
            if loop.time() >= end:
                return b""
            await asyncio.sleep(0.002)


def crc(data: bytes) -> bytes:
    value = 0xFFFF
    for byte in data:
        value ^= byte
        for _ in range(8):
            value = (value >> 1) ^ 0xA001 if value & 1 else value >> 1
    return value.to_bytes(2, "little")


def frame(rid: int, payload: bytes) -> bytes:
    body = bytes([len(payload) + 4, rid]) + payload
    return b"\x5a" + body + crc(body)


def drive(device: Callable[[int, int, bytes], List[Any]], body: Any) -> Any:
    async def go() -> Any:
        link = Link(device)
        async with SerialSession(SPEC, link) as session:
            return await body(session, link)

    return asyncio.run(go())


# ---------------------------------------------------------------------------------------- late replies


def test_a_late_reply_is_not_taken_as_the_answer_to_the_next_request() -> None:
    device = lambda cid, item, _: [(0.09 if item == 1 else 0, 3, bytes([item]))]  # noqa: E731

    async def body(session: SerialSession, link: Link) -> Any:
        return await session.send("get_a"), await session.send("get_b")

    first, second = drive(device, body)
    assert first.status is ExchangeStatus.TIMEOUT
    assert second.ok and second.fields["value"] == 2


def test_a_late_reply_is_dropped_by_a_new_session_on_the_same_link() -> None:
    async def body(session: SerialSession, link: Link) -> Any:
        await session.send("get_a")
        return await SerialSession(SPEC, link).send("get_b")

    assert drive(lambda c, item, _: [(0.09 if item == 1 else 0, 3, bytes([item]))], body).fields["value"] == 2


def test_waiting_telemetry_is_still_reported() -> None:
    async def body(session: SerialSession, link: Link) -> Any:
        link.rx.append((0, frame(9, b"") + frame(3, b"\x07")))
        return await session.send("get_b")

    exchange = drive(lambda c, item, _: [(0, 3, bytes([item]))], body)
    assert exchange.fields["value"] == 2 and [f.name for f in exchange.unsolicited] == ["beat"]


def test_a_fixed_parameter_can_be_a_correlation_field() -> None:
    raw = SPEC.model_dump(mode="json")
    raw["commands"][0]["response"]["fields"].insert(0, {"name": "item", "type": "uint8"})
    raw["commands"][0]["correlate"] = ["item"]
    spec = ProtocolSpec.model_validate(raw)

    async def go() -> Any:
        link = Link(lambda c, item, _: [(0, 3, bytes([item, 42]))])
        async with SerialSession(spec, link) as session:
            return await session.send("get_a")

    assert asyncio.run(go()).fields == {"item": 1, "value": 42}


# ------------------------------------------------------------------------------------------- multipart


@pytest.mark.parametrize("size", [1, 3, 4, 5, 9, 10, 11, 16, 17])
def test_the_first_packet_has_its_own_size(size: int) -> None:
    mp = SPEC.multipart[0]
    value = bytes(range(size))
    assert mp.write is not None
    packets = build_packets(mp, mp.write, value, 1)
    parts = [packets[0][3:], *[p[1:] for p in packets[1:]]]
    assert b"".join(parts) == value
    assert all(len(p) == limit for p, limit in zip(parts[:-1], [4] + [6] * len(parts), strict=False))


class Big:
    """A device that stays in the middle of an unfinished transfer."""

    def __init__(self, value: bytes = b"") -> None:
        self.value, self.sent, self.number = value, 0, 0
        self.got: Optional[Dict[str, Any]] = None

    def __call__(self, cid: int, item: int, p: bytes) -> List[Any]:
        if cid == 3:
            limit = 6 if self.number else 4
            head = bytes([self.number]) + (b"" if self.number else len(self.value).to_bytes(2, "little"))
            part = self.value[self.sent : self.sent + limit]
            self.sent, self.number = self.sent + len(part), self.number + 1
            reply = head + part + crc(self.value[: self.sent])
            if self.sent >= len(self.value):
                self.sent = self.number = 0
            return [(0, 3, reply)]
        expected = self.got["n"] if self.got else 0
        if p[0] != expected:
            self.got = None
            return [(0, 0x15, b"")]
        if self.got is None:
            self.got = {"n": 0, "total": int.from_bytes(p[1:3], "little"), "data": b""}
        self.got["data"] += p[1:] if p[0] else p[3:]
        self.got["n"] += 1
        if len(self.got["data"]) >= self.got["total"]:
            self.value, self.got = self.got["data"], None
        return [(0, 4, b"")]


def test_write_then_read_back() -> None:
    device = Big()

    async def body(session: SerialSession, link: Link) -> Any:
        return await MultipartTransfer(SPEC, "set_big").write(session, {}, bytes(range(23))), await MultipartTransfer(SPEC, "get_big").read(session)

    wrote, read = drive(device, body)
    assert wrote.ok and read.ok and read.data == bytes(range(23))
    assert wrote.progress.bytes_transferred == 23


@pytest.mark.parametrize("name", ["get_big", "set_big"])
def test_a_transfer_works_after_a_cancelled_one(name: str) -> None:
    device = Big(bytes(range(40)))

    async def body(session: SerialSession, link: Link) -> Any:
        async def run(cancel: bool) -> Any:
            job, calls = MultipartTransfer(SPEC, name), [0]

            def progress(_: Any) -> None:
                calls[0] += 1
                if cancel and calls[0] == 3:
                    job.cancel()

            if name == "get_big":
                return await job.read(session, on_progress=progress)
            return await job.write(session, {}, bytes(30), on_progress=progress)

        return await run(True), await run(False)

    first, second = drive(device, body)
    assert first.state is TransferState.CANCELLED and second.ok, second.error
    if name == "get_big":
        assert second.data == bytes(range(40))


# ------------------------------------------------------------------------------------- block transfers


def test_a_block_write_sends_offsets_pads_the_last_block_and_repeats_a_lost_one() -> None:
    lost = [True]

    def device(cid: int, item: int, p: bytes) -> List[Any]:
        if int.from_bytes(p[:4], "little") == 8 and lost.pop() if lost else False:
            return []
        return [(0, 4, b"")]

    async def body(session: SerialSession, link: Link) -> Any:
        job = BlockTransfer(SPEC, "set_image")
        return await job.write(session, {}, bytes(range(20))), link.log

    outcome, log = drive(device, body)
    assert outcome.ok and outcome.progress.percent_complete == 100
    assert {int.from_bytes(p[:4], "little"): p[4:] for _, _, p in log} == {0: bytes(range(8)), 8: bytes(range(8, 16)), 16: bytes(range(16, 20)) + b"\xff" * 4}


def test_a_refused_block_is_not_repeated() -> None:
    async def body(session: SerialSession, link: Link) -> Any:
        return await BlockTransfer(SPEC, "set_image").write(session, {}, bytes(20)), link.log

    outcome, log = drive(lambda *_: [(0, 0x15, b"")], body)
    assert outcome.state is TransferState.FAILED and "block 1 of 3" in outcome.error and len(log) == 1


@pytest.mark.parametrize("size", [0, 1, 10, 25])
def test_a_log_is_read_until_its_size(size: int) -> None:
    log, sent = bytes(range(size)), [0]

    def device(cid: int, item: int, p: bytes) -> List[Any]:
        if item == 5:
            sent[0] = 0
            return [(0, 3, size.to_bytes(2, "little"))]
        part = log[sent[0] : sent[0] + 10]
        sent[0] += len(part)
        return [(0, 3, part)]

    async def body(session: SerialSession, link: Link) -> Any:
        return await BlockTransfer(SPEC, "get_log").read(session)

    outcome = drive(device, body)
    assert outcome.ok and outcome.data == log and outcome.progress.total_bytes == size


def test_a_lost_part_of_a_log_ends_the_read_with_an_error() -> None:
    async def body(session: SerialSession, link: Link) -> Any:
        return await BlockTransfer(SPEC, "get_log").read(session), link.log

    outcome, log = drive(lambda c, item, p: [(0, 3, b"\x14\x00")] if item == 5 else [], body)
    assert outcome.state is TransferState.FAILED and "part 1" in outcome.error and len(log) == 2


@pytest.mark.parametrize(
    ("change", "message"),
    [
        ({"command": "nope"}, "not defined"),
        ({"block_size": None}, "needs block_size"),
        ({"data_param": "nope"}, "no 'nope' parameter"),
        ({"command": "set_big"}, "more than one transfer"),
    ],
)
def test_wrong_block_transfer_definitions_are_refused(change: Dict[str, Any], message: str) -> None:
    raw = {"name": "image", "direction": "write", "command": "set_image", "block_size": 8, **change}
    with pytest.raises(ValueError, match=message):
        _spec(block_transfers=[raw])


# ------------------------------------------------------------------------------ data before a trailer


def test_variable_data_may_be_followed_by_fixed_size_fields() -> None:
    specs = [FieldSpec(name="data", type="bytes"), FieldSpec(name="crc", type="uint16")]
    assert decode_fields(specs, b"\x01\x02\x03\x34\x12") == {"data": "010203", "crc": 0x1234}
    assert decode_fields(specs, b"\x34\x12") == {"data": "", "crc": 0x1234}
    with pytest.raises(CodecError, match="too short"):
        decode_fields(specs, b"\x01")
    with pytest.raises(CodecError, match="only by fixed-size fields"):
        decode_fields([FieldSpec(name="a", type="bytes"), FieldSpec(name="b", type="bytes")], b"\x01")
