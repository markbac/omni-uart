"""The settings used to open a port come from the protocol (#360)."""

import json

import pytest
import serial
from fastapi.testclient import TestClient

from omniuart.cli import main as cli_main
from omniuart.ui.app import app

SPEC = {
    "schema_version": "1.0.0",
    "metadata": {"name": "Even", "version": "1.0.0"},
    "serial_config": {"baudrate": 9600, "bytesize": 7, "parity": "even", "stopbits": 2, "flow_control": "software"},
    "framing": {"type": "delimited", "suffix": "\r\n", "integrity": {"algorithm": "none"}},
    "commands": [{"name": "ping", "id": "PING", "response": {"fields": [{"name": "r", "type": "string"}]}}],
}
LINE = {"bytesize": 7, "parity": "E", "stopbits": 2, "xonxoff": True, "rtscts": False}


@pytest.fixture()
def opened(monkeypatch):
    calls = []
    real_open = serial.serial_for_url

    def spy(url, **kwargs):
        calls.append(kwargs)
        return real_open(url, timeout=kwargs.get("timeout"))

    monkeypatch.setattr(serial, "serial_for_url", spy)
    return calls


@pytest.fixture()
def protocol(tmp_path, monkeypatch):
    path = tmp_path / "even.json"
    path.write_text(json.dumps(SPEC), encoding="utf-8")
    return str(path)


def test_web_connection_uses_and_reports_the_protocol_settings(opened, protocol, monkeypatch):
    from omniuart.core.models import load_protocol
    from omniuart.ui import routes

    monkeypatch.setattr(routes.catalog, "get_protocol", lambda name: load_protocol(SPEC))
    with TestClient(app) as client:
        try:
            res = client.post("/api/serial/connect", json={"port": "loop://", "baudrate": 19200, "protocol": "even"})
            assert res.status_code == 200, res.text
            assert LINE.items() <= opened[0].items() and opened[0]["baudrate"] == 19200  # the toolbar rate wins
            state = client.get("/api/serial/status").json()["connection"]
            assert (state["baudrate"], state["bytesize"], state["parity"], state["stopbits"], state["flow_control"]) == (19200, 7, "even", 2, "software")
            assert state["protocol"] == "even"
        finally:
            closed = client.post("/api/serial/disconnect").json()["connection"]
        assert closed["protocol"] is None and closed["parity"] == "none"


def test_replay_uses_the_protocol_settings(opened, protocol, tmp_path):
    log = tmp_path / "log.jsonl"
    log.write_text(json.dumps({"timestamp": 1.0, "direction": "TX", "raw_hex": "50 49", "length_bytes": 2}) + "\n", encoding="utf-8")
    assert cli_main(["replay", str(log), "--port", "loop://", "--protocol", protocol]) == 0
    assert LINE.items() <= opened[0].items() and opened[0]["baudrate"] == 9600
    assert cli_main(["replay", str(log), "--port", "loop://", "--protocol", protocol, "--baudrate", "4800"]) == 0
    assert opened[1]["baudrate"] == 4800 and opened[1]["parity"] == "E"
    assert cli_main(["replay", str(log), "--port", "loop://"]) == 0
    assert opened[2]["baudrate"] == 115200 and "parity" not in opened[2]


def test_page_warns_when_the_selected_protocol_needs_other_settings():
    page = TestClient(app).get("/").text
    assert 'id="linkSettings"' in page and "this protocol uses" in page
