"""The bundled ``iot_multi_sensor`` protocol and its simulated device: every item, and the update, lock and log steps."""

from __future__ import annotations

import asyncio
from pathlib import Path
from typing import Any, Callable, Dict, List

import pytest

from omniuart.core.block_transfer import BlockTransfer
from omniuart.core.codec import default_value
from omniuart.core.models import CommandSpec, load_protocol
from omniuart.core.multi_sensor import _SETTINGS, MultiSensorDevice
from omniuart.core.multipart import MultipartTransfer
from omniuart.core.session import Exchange, ExchangeStatus, SerialSession
from omniuart.core.transport import VirtualTransport
from omniuart.ui.connection import VIRTUAL_PORT, ConnectionManager

SPEC = load_protocol(Path(__file__).parent.parent / "examples" / "protocols" / "iot_multi_sensor.yaml")
START = 1_800_000_000.0


class Bench:
    """A sensor with a clock that the test moves."""

    def __init__(self) -> None:
        self.time = START
        self.device = MultiSensorDevice(SPEC, now=lambda: self.time)

    def run(self, body: Callable[[SerialSession], Any]) -> Any:
        async def go() -> Any:
            transport = VirtualTransport(SPEC, latency_ms=0, jitter_ms=0)
            transport.device = self.device
            async with SerialSession(SPEC, transport) as session:
                return await body(session)

        return asyncio.run(go())

    def send(self, name: str, **params: Any) -> Exchange:
        async def body(session: SerialSession) -> Exchange:
            cmd = SPEC.get_command(name)
            assert cmd is not None
            timeout = 30 if name in ("restart", "install_firmware") else None
            return await session.send(cmd, params, multipart=False, timeout_ms=timeout)

        return self.run(body)


def _plain(kind: str) -> List[CommandSpec]:
    found = []
    for cmd in SPEC.commands:
        if SPEC.multipart_for(cmd) is None and SPEC.block_transfer_for(cmd) is None and cmd.name.startswith(kind):
            found.append(cmd)
    return found


@pytest.mark.parametrize("cmd", _plain("get_"), ids=lambda c: c.name)
def test_every_item_can_be_read(cmd: CommandSpec) -> None:
    exchange = Bench().send(cmd.name)
    assert exchange.ok, exchange.error
    assert cmd.response is not None and set(exchange.fields) == {f.name for f in cmd.response.fields}


@pytest.mark.parametrize("cmd", _plain("set_"), ids=lambda c: c.name)
def test_every_setting_is_kept(cmd: CommandSpec) -> None:
    bench = Bench()
    values: Dict[str, Any] = {}
    for p in cmd.parameters:
        if p.name == "item":
            continue
        top = p.max if p.max is not None else 1 if p.options else 1_900_000_000 if p.name == "clock" else default_value(p)
        values[p.name] = "New" if p.type.value == "string" else top
    assert bench.send(cmd.name, **values).ok
    reader = SPEC.get_command("get_" + cmd.name[4:])
    if reader is None:
        assert cmd.name == "set_wifi_password"  # can only be written
        return
    assert bench.send(reader.name).fields == values


def test_the_settings_match_the_protocol() -> None:
    written = {p.name for c in _plain("set_") for p in c.parameters} - {"item", "clock"}
    assert written == set(_SETTINGS)


def test_values_out_of_range_and_a_locked_sensor_are_refused() -> None:
    bench = Bench()
    raw = bench.device.codec.encode_command("set_alarm_volume", {"alarm_volume": 100})
    limit = next(p for c in SPEC.commands if c.name == "set_alarm_volume" for p in c.parameters if p.name == "alarm_volume")
    assert limit.max == 100
    body = bytearray(raw)
    body[-3] = 101  # the value, in front of the CRC
    from omniuart.core.crc import calculate_crc

    body[-2:] = calculate_crc(bytes(body[2:-2]), "crc16_ccitt_false").to_bytes(2, "big")
    reply = bench.device.codec.extract_frames(bench.device.handle(bytes(body)), direction="any")[0][0]
    assert reply.message_id == 0xE3

    assert bench.send("set_settings_lock", settings_lock=1).ok
    refused = bench.send("set_location", location="Here")
    assert refused.status is ExchangeStatus.DEVICE_ERROR and "locked" in str(refused.error)
    assert bench.send("get_location").fields["location"] == "First floor"
    assert bench.send("press_button", button=0, press=0).ok
    assert bench.send("set_settings_lock", settings_lock=0).ok
    assert bench.send("set_location", location="Here").ok


def test_the_room_changes_with_time() -> None:
    bench = Bench()
    seen: Dict[str, set[Any]] = {"presence": set(), "movement": set(), "temperature": set(), "air_quality": set()}
    for step in range(240):
        bench.time = START + step * 3
        values = bench.device.values()
        for name, found in seen.items():
            found.add(values[name])
        assert 0 <= values["humidity"] <= 100 and values["dew_point"] < values["temperature"]
        assert all(len(values[line]) == 16 for line in ("line_1", "line_2"))
        assert values["presence"] or not (values["people_count"] or values["breathing_rate"] or values["distance"])
    assert seen["presence"] == {0, 1} and seen["movement"] == {0, 1, 2} and len(seen["temperature"]) > 50


def test_the_buttons_change_the_display() -> None:
    bench = Bench()
    line = lambda n=1: bench.send("get_display_text").fields[f"line_{n}"].strip()  # noqa: E731
    assert line() == "Temperature" and " C " in line(2)
    bench.send("press_button", button=0, press=1)
    assert " F " in line(2)
    bench.send("press_button", button=0, press=0)
    assert line() == "Air quality"
    bench.send("press_button", button=1, press=0)
    bench.send("press_button", button=1, press=0)
    assert line() == "Battery"

    bench.send("set_temperature_alarm_limit", temperature_alarm_limit=-20)
    assert bench.send("get_alarm_state").fields["alarm_state"] == 2 and line() == "TEMPERATURE HIGH"
    bench.send("press_button", button=1, press=1)
    assert line() == "Battery"


def test_a_firmware_update_needs_its_steps_in_order() -> None:
    bench = Bench()
    image = bytes(range(256)) * 5 + b"end"

    def upload() -> Any:
        async def body(session: SerialSession) -> Any:
            return await BlockTransfer(SPEC, "write_firmware_image").write(session, {}, image)

        return bench.run(body)

    assert bench.send("erase_update_storage").status is ExchangeStatus.DEVICE_ERROR
    assert "not allowed now" in upload().error
    assert bench.send("install_firmware").status is ExchangeStatus.DEVICE_ERROR
    assert bench.send("allow_update").ok and bench.send("erase_update_storage").ok
    assert upload().ok
    assert bench.device.image is not None and bytes(bench.device.image) == image.ljust(6 * 256, b"\xff")
    bench.time += 50
    assert bench.send("install_firmware").status is ExchangeStatus.TIMEOUT  # it restarts and never answers
    assert bench.send("get_firmware_version").fields["firmware_version"] == "2.5.0"
    assert bench.send("get_uptime").fields["uptime"] == 0
    assert bench.send("install_firmware").status is ExchangeStatus.DEVICE_ERROR


@pytest.mark.parametrize("size", [1, 124, 125, 252, 253, 1500])
def test_the_certificate_is_kept(size: int) -> None:
    value = bytes(i * 7 % 251 for i in range(size))

    async def body(session: SerialSession) -> Any:
        wrote = await MultipartTransfer(SPEC, "set_server_certificate").write(session, {}, value)
        return wrote, await MultipartTransfer(SPEC, "get_server_certificate").read(session)

    wrote, read = Bench().run(body)
    assert wrote.ok and read.ok and read.data == value


def test_the_log_is_read_in_parts_and_can_be_cleared() -> None:
    bench = Bench()
    for n in range(20):
        bench.send("set_alarm_volume", alarm_volume=n)

    def read() -> Any:
        async def body(session: SerialSession) -> Any:
            return await BlockTransfer(SPEC, "read_event_log").read(session)

        return bench.run(body)

    first = read()
    assert first.ok and first.data.count(b"alarm_volume changed\n") == 20 and first.data == read().data
    assert first.data.startswith(b"2027-01-15 08:00:00 started\n")
    assert bench.send("clear_event_log").ok and read().data == b""


def test_reset_and_automatic_reports() -> None:
    bench = Bench()
    bench.send("set_device_name", device_name="Lab")
    bench.send("set_automatic_reports", automatic_reports=1)
    bench.time += 6
    exchange = bench.send("get_co2")
    assert [f.name for f in exchange.unsolicited] == ["air_report"] and exchange.fields["co2"] > 400
    assert bench.send("get_co2").unsolicited == []
    assert bench.send("factory_reset").ok
    assert bench.send("get_device_name").fields["device_name"] == "Meeting room"


def test_the_web_connection_keeps_one_sensor_until_it_disconnects() -> None:
    async def go() -> List[str]:
        link, names = ConnectionManager(), []
        await link.connect(VIRTUAL_PORT, 115200, True, True)
        async with link.use(SPEC) as session:
            await session.send("set_device_name", {"device_name": "Lab"})
        async with link.use(SPEC) as session:
            names.append((await session.send("get_device_name")).fields["device_name"])
        await link.disconnect()
        await link.connect(VIRTUAL_PORT, 115200, True, True)
        async with link.use(SPEC) as session:
            names.append((await session.send("get_device_name")).fields["device_name"])
        return names

    assert asyncio.run(go()) == ["Lab", "Meeting room"]


def test_the_live_stream_continues_after_an_upload() -> None:
    import base64
    import time

    from fastapi.testclient import TestClient

    from omniuart.ui.app import app

    with TestClient(app) as client, client.websocket_connect("/ws/serial") as stream:
        assert stream.receive_json()["event"] == "connected"
        proto = {"port": VIRTUAL_PORT, "baudrate": 115200, "protocol": "iot_multi_sensor"}
        assert client.post("/api/serial/connect", json=proto).status_code == 200
        body = {"command": "set_server_certificate", "params": {}, "confirm": True, "data_base64": base64.b64encode(bytes([0, 200, 255])).decode()}
        job = client.post("/api/device/iot_multi_sensor/multipart", json=body).json()
        for _ in range(100):
            job = client.get(f"/api/device/iot_multi_sensor/transfer/{job['job_id']}").json()
            if job["done"]:
                break
            time.sleep(0.02)
        assert job["state"] == "completed"
        assert client.post("/api/send/iot_multi_sensor", json={"command": "get_co2", "params": {}}).status_code == 200
        events = [stream.receive_json() for _ in range(4)]
        client.post("/api/serial/disconnect")
    assert [e["command_name"] for e in events] == ["set_server_certificate"] * 2 + ["get_co2"] * 2
    assert events[0]["decoded_fields"]["packet"].endswith("00C8FF")
