"""Every serial setting, from the protocol file to what the operating system is told."""

import asyncio
import ctypes
import itertools
import sys
import time

import pytest
import serial
from pydantic import ValidationError

from omniuart.core.catalog import CatalogManager
from omniuart.core.kit_adapter import parse_kit_protocol
from omniuart.core.models import ProtocolSpec, SerialConfig
from omniuart.core.session import read_available
from omniuart.core.transport import HardwareSerialTransport

COMBINATIONS = list(
    itertools.product((5, 6, 7, 8), ("none", "even", "odd", "mark", "space"), (1, 1.5, 2), ("none", "hardware", "software"))
)


def make(bits=8, parity="none", stop=1, flow="none", rate=9600, **more):
    return SerialConfig(baudrate=rate, bytesize=bits, parity=parity, stopbits=stop, flow_control=flow, **more)


def run(coro):
    return asyncio.run(asyncio.wait_for(coro, 30))


# ---------------------------------------------------------------------- the model
@pytest.mark.parametrize(
    "bad",
    [
        {"parity": "evn"},
        {"parity": "E"},
        {"stopbits": 3},
        {"bytesize": 4},
        {"bytesize": 10},
        {"flow_control": "rts_cts"},
        {"flow_control": "rts-cts"},
        {"timeout_ms": 0},
        {"rs485_turnaround_ms": -1},
        {"baudrate": 0},
        {"rs485_rts_mode": True, "flow_control": "hardware"},
    ],
)
def test_a_wrong_setting_is_refused_when_the_protocol_loads(bad):
    with pytest.raises(ValidationError):
        SerialConfig(**{"baudrate": 9600, **bad})


@pytest.mark.parametrize(
    "config, text",
    [
        (make(), "8N1"),
        (make(7, "even", 2), "7E2"),
        (make(5, "mark", 1.5, "software"), "5M1.5 XON/XOFF"),
        (make(8, "Odd", 1, "Hardware"), "8O1 RTS/CTS"),
        (make(rs485_rts_mode=True), "8N1 RS-485"),
    ],
)
def test_summary(config, text):
    assert config.summary == text


def test_character_time_counts_every_bit():
    assert make(8, "even", 1, rate=300).char_ms() == pytest.approx(11 * 1000 / 300)
    assert make(7, "none", 1.5).char_ms(4800) == pytest.approx(9.5 * 1000 / 4800)


def spec_with(serial_config, response):
    return ProtocolSpec.model_validate(
        {
            "metadata": {"name": "T", "version": "1.0.0"},
            "serial_config": serial_config,
            "framing": {"type": "delimited", "suffix": "\r\n"},
            "commands": [{"name": "a", "id": "A", "response": response}],
        }
    )


def test_timeout_ms_is_the_default_for_responses():
    def timeout(serial_config, response):
        return spec_with(serial_config, response).commands[0].response.timeout_ms

    assert timeout({"baudrate": 9600, "timeout_ms": 2500}, {}) == 2500
    assert timeout({"baudrate": 9600, "timeout_ms": 2500}, {"timeout_ms": 300}) == 300
    assert timeout({"baudrate": 9600}, {}) == 1000


# ---------------------------------------------------------------------- kit protocols
def kit(**physical):
    return parse_kit_protocol(
        {"title": "K", "version": "1.0.0", "physicalLayer": physical, "framing": {"style": "binary"}, "commands": []}
    ).serial_config


def test_kit_default_baud_rate_wins_over_the_list():
    assert kit(baudRate=[300, 2400], defaultBaudRate=2400).baudrate == 2400
    assert kit(baudRate=[300, 2400]).baudrate == 300
    assert kit(baudRate=9600).baudrate == 9600
    assert kit().baudrate == 115200


def test_kit_flow_control_parity_and_rs485():
    assert kit(flowControl="xon-xoff").flow_control == "software"
    assert kit(flowControl="rts-cts").flow_control == "hardware"
    assert kit(hardwareFlowControl=True).flow_control == "hardware"
    assert kit(hardwareFlowControl=False).flow_control == "none"
    assert kit(transmitEnableControl="rts-toggle").rs485_rts_mode is True
    assert kit(transmitEnableControl="automatic").rs485_rts_mode is False
    for wrong in ({"parity": "evn"}, {"flowControl": "dtr-dsr"}):
        with pytest.raises(ValueError):
            kit(**wrong)


@pytest.mark.parametrize("flow, rs485", [("none", False), ("hardware", False), ("software", False), ("none", True)])
def test_conversion_to_kit_and_asyncapi_keeps_the_serial_settings(tmp_path, flow, rs485):
    import json

    from omniuart.core.asyncapi_exporter import export_asyncapi_dict
    from omniuart.core.asyncapi_importer import import_asyncapi
    from omniuart.linter import convert_protocol_to_kit

    spec = spec_with(
        {"baudrate": 4800, "bytesize": 7, "parity": "odd", "stopbits": 2, "flow_control": flow, "rs485_rts_mode": rs485}, {}
    )
    path = tmp_path / "p.json"
    path.write_text(json.dumps(spec.model_dump(mode="json")), encoding="utf-8")
    assert parse_kit_protocol(convert_protocol_to_kit(path, lossy=True)).serial_config == spec.serial_config

    doc = export_asyncapi_dict(spec)
    assert spec.serial_config.summary in doc["servers"]["serial_link"]["description"]
    assert import_asyncapi(doc)[0].serial_config == spec.serial_config
    del doc["x-omniuart"]["serial"]  # a document without the extension still has the server binding
    plain = import_asyncapi(doc)[0].serial_config
    assert (plain.baudrate, plain.bytesize, plain.parity, plain.stopbits, plain.flow_control) == (4800, 7, "odd", 2, flow)


def test_every_bundled_protocol_opens_a_port_or_says_why_not():
    catalog = CatalogManager()
    refused = []

    async def go(name, config):
        port = HardwareSerialTransport("loop://", config.baudrate, serial_config=config)
        try:
            await port.open()
        except ValueError as exc:
            refused.append((name, str(exc)))
        finally:
            await port.close()

    for path in catalog.list_protocol_files():
        run(go(path.stem, catalog.get_protocol(path.name).serial_config))
    assert [name for name, _ in refused] == ["multidrop-9bit-uart-interface"]
    assert "9 data bits" in refused[0][1]


# ---------------------------------------------------------------------- what PySerial and the system are told
@pytest.mark.parametrize("bits, parity, stop, flow", COMBINATIONS)
def test_every_combination_reaches_pyserial(bits, parity, stop, flow):
    async def go():
        port = HardwareSerialTransport("loop://", 19200, serial_config=make(bits, parity, stop, flow))
        await port.open()
        try:
            s = port._serial
            assert (s.baudrate, s.bytesize, s.parity, s.stopbits) == (19200, bits, parity[0].upper(), stop)
            assert (s.rtscts, s.xonxoff, s.dsrdtr) == (flow == "hardware", flow == "software", False)
            await port.write(b"\x00\x55")
            assert await port.read(2, 500) == b"\x00\x55"
        finally:
            await port.close()

    run(go())


@pytest.mark.skipif(sys.platform != "win32", reason="Windows device control block")
def test_every_combination_reaches_the_windows_driver(monkeypatch):
    from serial import serialwin32, win32

    seen = []

    def set_state(handle, ref):
        dcb = ref._obj
        seen.append({n: getattr(dcb, n) for n in ("BaudRate", "ByteSize", "Parity", "StopBits", "fRtsControl", "fDtrControl", "fOutxCtsFlow", "fOutX", "fInX", "fOutxDsrFlow")})
        return 1

    monkeypatch.setattr(win32, "CreateFile", lambda *a: 4242)
    monkeypatch.setattr(win32, "CreateEvent", lambda *a: 1)
    monkeypatch.setattr(win32, "SetCommState", set_state)
    for name in ("SetupComm", "GetCommTimeouts", "SetCommTimeouts", "SetCommMask", "GetCommState", "PurgeComm", "CloseHandle", "CancelIoEx", "EscapeCommFunction"):
        monkeypatch.setattr(win32, name, lambda *a: 1)
    monkeypatch.setattr(serialwin32.Serial, "_close", lambda self: None)

    def open_with(config, **pins):
        seen.clear()

        async def go():
            port = HardwareSerialTransport("COM250", 57600, serial_config=config, **pins)
            await port.open()
            await port.close()

        run(go())
        return seen

    parities = {"none": 0, "odd": 1, "even": 2, "mark": 3, "space": 4}
    for bits, parity, stop, flow in COMBINATIONS:
        dcb = open_with(make(bits, parity, stop, flow))[-1]
        assert (dcb["BaudRate"], dcb["ByteSize"], dcb["Parity"], dcb["StopBits"]) == (57600, bits, parities[parity], {1: 0, 1.5: 1, 2: 2}[stop])
        assert dcb["fRtsControl"] == (2 if flow == "hardware" else 1)  # 2 is handshake, 1 is on
        assert dcb["fOutxCtsFlow"] == (flow == "hardware") and dcb["fOutxDsrFlow"] == 0
        assert dcb["fOutX"] == dcb["fInX"] == (flow == "software")
        assert dcb["fDtrControl"] == 1
    # Lines that must stay off are never switched on, not even while the port opens: that resets many boards.
    assert all(d["fRtsControl"] == 0 and d["fDtrControl"] == 0 for d in open_with(make(), rts=False, dtr=False))
    assert all(d["fRtsControl"] == 0 for d in open_with(make(rs485_rts_mode=True)))
    assert ctypes.sizeof(win32.DCB) == 28


@pytest.mark.skipif(sys.platform == "win32", reason="POSIX terminal attributes")
def test_every_combination_reaches_termios(monkeypatch):
    import os
    import termios

    real, seen = termios.tcsetattr, []
    monkeypatch.setattr(termios, "tcsetattr", lambda fd, when, attrs: (seen.append(attrs), real(fd, when, attrs))[1])
    master, slave = os.openpty()
    cmspar = 0o10000000000
    try:
        for bits, parity, stop, flow in COMBINATIONS:
            seen.clear()

            async def go(config):
                port = HardwareSerialTransport(os.ttyname(slave), 57600, serial_config=config)
                await port.open()
                await port.close()

            try:
                run(go(make(bits, parity, stop, flow)))
            except (OSError, serial.SerialException, termios.error):
                pass  # a pseudo terminal cannot do every setting; what was asked for is what counts
            iflag, _, cflag, _, ispeed, ospeed = seen[0][:6]
            assert ispeed == ospeed == termios.B57600
            assert cflag & termios.CSIZE == {5: termios.CS5, 6: termios.CS6, 7: termios.CS7, 8: termios.CS8}[bits]
            assert bool(cflag & termios.CSTOPB) == (stop > 1)
            assert bool(cflag & termios.PARENB) == (parity != "none")
            assert bool(cflag & termios.PARODD) == (parity in ("odd", "mark"))
            assert bool(cflag & termios.CRTSCTS) == (flow == "hardware")
            assert bool(iflag & termios.IXON) == bool(iflag & termios.IXOFF) == (flow == "software")
            if sys.platform.startswith("linux"):
                assert bool(cflag & cmspar) == (parity in ("mark", "space"))
    finally:
        os.close(master)
        os.close(slave)


# ---------------------------------------------------------------------- RTS, blocked writes and slow lines
class FakePort:
    """A port that records its RTS line and can stop taking data, as a device with CTS off does."""

    def __init__(self, stuck=False):
        self.events, self.stuck, self.is_open = [], stuck, True
        self.write_timeout = self.timeout = 5.0
        self.out_waiting = 0
        self.dtr = True

    rts = property(lambda self: None, lambda self, on: self.events.append((time.monotonic(), "rts", on)))

    def write(self, data):
        self.events.append((time.monotonic(), "write", bytes(data)))
        self.out_waiting = len(data) if self.stuck else 0
        return len(data)

    def flush(self):
        assert not self.stuck, "flush would wait for ever"

    def reset_output_buffer(self):
        self.out_waiting = 0

    def close(self):
        self.is_open = False


def transport_on(port, config):
    transport = HardwareSerialTransport("COM250", config.baudrate, serial_config=config)
    transport._serial = port
    return transport


def test_rs485_holds_rts_until_the_last_character_has_left():
    port = FakePort()
    run(transport_on(port, make(rate=1200, rs485_rts_mode=True, rs485_turnaround_ms=20)).write(b"12345678"))
    (on, *first), (sent, *second), (off, *third) = port.events
    assert [first, second, third] == [["rts", True], ["write", b"12345678"], ["rts", False]]
    assert sent - on >= 0.018
    assert off - sent >= 8 * 10 / 1200 + 0.018  # the sending time at 1200 baud, and the turnaround


def test_rs485_releases_rts_when_the_write_fails():
    port = FakePort()
    port.write = lambda data: (_ for _ in ()).throw(OSError("unplugged"))
    with pytest.raises(OSError):
        run(transport_on(port, make(rs485_rts_mode=True)).write(b"x"))
    assert port.events[-1][1:] == ("rts", False)


@pytest.mark.parametrize("config", [make(flow="hardware"), make(rs485_rts_mode=True)])
def test_rts_is_left_alone_when_the_settings_use_it(config):
    port = FakePort()
    run(transport_on(port, config).set_pin_state("rts", True))
    assert port.events == []


@pytest.mark.parametrize("flow, reason", [("hardware", "CTS"), ("software", "XOFF")])
def test_a_device_that_refuses_data_ends_the_write_with_a_reason(monkeypatch, flow, reason):
    monkeypatch.setattr("omniuart.core.transport._WRITE_STALL_S", 0.2)
    port = FakePort(stuck=True)
    started = time.monotonic()
    with pytest.raises(serial.SerialTimeoutException, match=reason):
        run(transport_on(port, make(flow=flow)).write(b"hello"))
    assert time.monotonic() - started < 2 and port.out_waiting == 0


def test_a_long_write_on_a_slow_line_gets_the_time_it_needs():
    port = FakePort()
    run(transport_on(port, make(rate=300)).write(bytes(600)))  # 20 s at 300 baud
    assert port.write_timeout >= 25


def test_a_text_reply_at_300_baud_is_read_whole():
    class Slow(FakePort):
        """One character each 40 ms, longer than the usual quiet gap of 30 ms."""

        left = list(b"OK 42\r\n")

        def read(self, size):
            time.sleep(min(0.04, self.timeout))
            return bytes([self.left.pop(0)]) if self.timeout >= 0.04 and self.left else b""

    assert run(read_available(transport_on(Slow(), make(8, "even", rate=300)), 500)) == b"OK 42\r\n"


# ---------------------------------------------------------------------- web, command line and desktop
def test_web_connect_uses_the_protocol_rate_and_refuses_an_unknown_protocol():
    from fastapi.testclient import TestClient

    from omniuart.ui.app import app

    with TestClient(app) as client:
        try:
            state = client.post("/api/serial/connect", json={"port": "loop://", "protocol": "mbus-short-uart-interface"}).json()["connection"]
            assert (state["baudrate"], state["parity"]) == (2400, "even")
            state = client.post("/api/serial/connect", json={"port": "loop://", "protocol": "modbus-rtu-uart-interface"}).json()["connection"]
            assert state["rs485_rts_mode"] is True
            assert client.post("/api/serial/connect", json={"port": "loop://"}).json()["connection"]["baudrate"] == 115200
            client.post("/api/serial/disconnect")
            refused = client.post("/api/serial/connect", json={"port": "loop://", "protocol": "no-such-protocol"})
            assert refused.status_code == 422 and "no-such-protocol" in refused.json()["detail"]
            nine = client.post("/api/serial/connect", json={"port": "loop://", "protocol": "multidrop-9bit-uart-interface"})
            assert nine.status_code == 400 and "9 data bits" in nine.json()["detail"]
            assert client.get("/api/serial/status").json()["connection"]["connected"] is False
        finally:
            client.post("/api/serial/disconnect")


@pytest.mark.parametrize("rate", ["0", "-9600", "fast"])
def test_command_line_refuses_a_wrong_baud_rate(rate, capsys):
    from omniuart.cli import main

    with pytest.raises(SystemExit) as stop:
        main(["send", "ascii_device", "TEST", "--port", "loop://", f"--baudrate={rate}"])
    assert stop.value.code == 2 and "--baudrate" in capsys.readouterr().err


def test_desktop_toolbar_takes_every_setting_from_the_protocol():
    tk = pytest.importorskip("tkinter")
    from omniuart.desktop.app import OmniUARTDesktopApp
    from omniuart.desktop.views import ConnectionToolbar

    try:
        root = tk.Tk()
    except tk.TclError:
        pytest.skip("no display")
    root.withdraw()
    try:
        sent = []
        bar = ConnectionToolbar(root, on_connect_toggle=sent.append, catalog=CatalogManager())
        for name in ("console-xonxoff-uart-interface", "modbus-rtu-uart-interface", "dmx512-uart-interface", "hci-h4-uart-interface"):
            spec = CatalogManager().get_protocol(name)
            bar.proto_var.set(spec.metadata.name)
            bar._on_proto_select()
            assert bar.stopbits_var.get() in bar.stopbits_combo["values"]
            bar._toggle_connection()
            assert OmniUARTDesktopApp._serial_config(None, sent[-1]) == spec.serial_config
    finally:
        root.destroy()
