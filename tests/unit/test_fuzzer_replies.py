"""Text error replies, telemetry and refused valid requests in a fuzz campaign (#359)."""

import asyncio

import pytest

from omniuart.core.catalog import CatalogManager
from omniuart.core.codec import FrameCodec
from omniuart.core.fuzzer import FuzzOutcome, ProtocolFuzzer
from omniuart.core.models import load_protocol
from omniuart.core.session import create_transport
from tests.unit.test_fuzzer_outcomes import SPEC_YAML, FakeDevice

TEXT_YAML = """
schema_version: "1.0.0"
metadata: {name: T, version: "1.0.0"}
serial_config: {baudrate: 9600}
framing: {type: delimited, prefix: "AT+", delimiter: ",", suffix: "\\r\\n", integrity: {algorithm: none}}
commands:
  - name: power
    id: POWER
    parameters: [{name: dbm, type: int8, min: -10, max: 20, default: 14}]
    response: {fields: [{name: r, type: string}], error_patterns: ["^ERROR"]}
"""
BINARY_YAML = SPEC_YAML + """
telemetry:
  - {name: tick, id: 0x70, fields: [{name: n, type: uint8, default: 1}]}
error_replies:
  - {name: nak, id: 0xE0}
"""


def run(spec, device, **kwargs):
    fuzzer = ProtocolFuzzer(spec, seed=1)
    return asyncio.run(fuzzer.run_campaign(device, timeout_ms=40, **kwargs))


def text_device(spec, bad_reply, good_reply=b"OK\r\n"):
    codec = FrameCodec(spec)
    return FakeDevice(lambda req: bad_reply if codec.check_request(req)[1] else good_reply)


def test_declared_text_error_is_a_refusal():
    spec = load_protocol(TEXT_YAML)
    report = run(spec, text_device(spec, b"ERROR\r\n"))
    assert set(report.outcomes) == {"ACCEPTED", "CORRECTLY_REJECTED"} and report.passed


def test_undeclared_text_error_is_not_assumed_to_be_a_refusal():
    spec = load_protocol(TEXT_YAML.replace('"^ERROR"', '"^FAIL"'))
    assert run(spec, text_device(spec, b"ERROR\r\n")).unexpected_count > 0


def test_refused_valid_request_has_its_own_outcome():
    spec = load_protocol(TEXT_YAML)
    report = run(spec, FakeDevice(lambda req: b"ERROR\r\n"))
    assert report.results[0].status is FuzzOutcome.REFUSED and report.refused_count >= 1
    assert not report.passed  # every valid request was refused, so nothing was tested


def test_a_refusal_among_answered_requests_does_not_fail_the_campaign():
    spec = load_protocol(BINARY_YAML)
    codec = FrameCodec(spec)
    replies = iter([codec.encode_message(0xE0, b"")])

    def behaviour(req):
        return b"" if codec.check_request(req)[1] else next(replies, codec.encode_response("read"))

    fuzzer = ProtocolFuzzer(spec, seed=1)
    fuzzer.select_vectors = lambda n: [v for v in fuzzer.generate_vectors_for_command(spec.commands[0]) if v.strategy == "valid"] * 2
    report = asyncio.run(fuzzer.run_campaign(FakeDevice(behaviour), timeout_ms=40))
    assert [r.status.value for r in report.results] == ["REFUSED", "ACCEPTED"] and report.passed


def test_telemetry_is_not_an_answer():
    spec = load_protocol(BINARY_YAML)
    codec = FrameCodec(spec)
    tick = codec.encode_message(0x70, b"\x01")
    answering = FakeDevice(lambda req: tick + (b"" if codec.check_request(req)[1] else codec.encode_response("read")))
    report = run(spec, answering)
    assert report.passed and all("tick" in r.telemetry for r in report.results)

    silent = run(spec, FakeDevice(lambda req: tick))
    assert set(silent.outcomes) == {"TIMEOUT", "HANG"}  # telemetry does not satisfy the liveness probe either


def test_telemetry_without_a_pause_does_not_keep_the_campaign_reading():
    spec = load_protocol(BINARY_YAML)
    tick = FrameCodec(spec).encode_message(0x70, b"\x01")

    class Streaming(FakeDevice):
        async def read(self, size=1, timeout_ms=1000):
            await asyncio.sleep(0)
            if not self._buf:
                self._buf.extend(tick)
            return await super().read(size, timeout_ms)

    async def campaign():
        return await asyncio.wait_for(ProtocolFuzzer(spec, seed=1).run_campaign(Streaming(lambda req: b""), timeout_ms=20), 20)

    assert asyncio.run(campaign()).results[0].status is FuzzOutcome.TIMEOUT


@pytest.mark.parametrize(
    "line, problem",
    [
        (b"AT+POWER,14\r\n", None),
        (b"AT+POWER,21\r\n", "maximum"),
        (b"AT+POWER,x\r\n", "do not match"),
        (b"AT+POWER,999\r\n", ""),
        (b"AT+POWER\r\n", "do not match|unknown"),
        (b"AT+PO\r\n", "unknown"),
        (b"AT+POWER,14", "line"),
        (b"AT+POWER,\xde\r\n", "UTF-8"),
    ],
)
def test_check_request_applies_the_rules_of_a_text_protocol(line, problem):
    import re

    _, found = FrameCodec(load_protocol(TEXT_YAML)).check_request(line)
    assert found is None if problem is None else found is not None and re.search(problem, found)


@pytest.mark.parametrize("name", ["modbus-rtu-uart-interface", "at-commands-uart-interface", "ascii_device", "iot_multi_sensor"])
def test_simulated_examples_reject_what_their_protocol_forbids(name):
    spec = CatalogManager().get_protocol(name)
    report = run(spec, create_transport(spec, virtual=True), max_vectors=60)
    assert report.passed, report.outcomes
