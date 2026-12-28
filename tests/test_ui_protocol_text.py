"""The Device page: rows, transfers, the device bar and the display, and protocol text shown only as text.

These tests run the page's own JavaScript in Node with a small DOM.
"""

from __future__ import annotations

import json
import shutil
import subprocess
from typing import Any

import pytest

from omniuart.ui.device_page import DEVICE_JS

NODE = shutil.which("node")

pytestmark = pytest.mark.skipif(NODE is None, reason="Node.js is not installed")

# There is deliberately no HTML parser: assigning innerHTML throws, because protocol text must never become markup.
DOM = r"""
class Node {
  constructor(tag, text) { this.tag = tag; this.text = text; this.children = []; this.style = {}; this.on = {}; this.value = ""; this.returnValue = "";
    const names = new Set(); this.classList = {add: n => names.add(n), remove: n => names.delete(n), contains: n => names.has(n)}; }
  get textContent() { return this.tag ? this.children.map(c => c.textContent).join("") : this.text; }
  set textContent(value) { this.children = value === "" ? [] : [new Node(null, String(value))]; }
  get innerHTML() { throw new Error("innerHTML must not be used"); }
  set innerHTML(value) { throw new Error("innerHTML must not be used"); }
  _nodes(items) { return items.map(i => i instanceof Node ? i : new Node(null, String(i))); }
  append(...items) { this.children.push(...this._nodes(items)); }
  replaceChildren(...items) { this.children = this._nodes(items); }
  addEventListener(name, handler) { (this.on[name] = this.on[name] || []).push(handler); }
  async fire(name) { for (const h of this.on[name] || []) await h({}); }
  setAttribute(name, value) { if (/^on/i.test(name)) throw new Error("inline handler " + name); this[name] = String(value); }
  showModal() { asked.push(byId.askText.textContent); this.returnValue = answer; setTimeout(() => this.fire("close"), 0); }
  all(tag) { return this.children.flatMap(c => c.tag ? [...(!tag || c.tag === tag ? [c] : []), ...c.all(tag)] : []); }
}
const byId = new Proxy({}, {get: (t, id) => (t[id] = t[id] || new Node("div"))});
const document = {hidden: false, getElementById: id => byId[id], createElement: tag => new Node(tag)};
const switchWorkspace = () => {};
const currentProtoId = "a b.yaml";
let isConnected = true, currentSpec = null, answer = "yes";
const asked = [], sent = [], out = {};
let reply = () => ({status: 200, body: {decoded_response: {}}});
const fetch = async (url, options) => {
  const call = {url, body: options ? JSON.parse(options.body) : null};
  if (options) sent.push(call);
  const {status, body} = reply(call);
  return {status, json: async () => body};
};
const rows = () => byId.itemRows.children;
const button = (row, text) => row.all("button").find(b => b.textContent === text);
const press = (row, text) => button(row, text).fire("click");
const message = row => row.children.find(c => (c.className || "").startsWith("item-message")).textContent;
"""

MARKUP = '<img src=x onerror="window.__xss=1">'
QUOTES = "a');window.__xss=1;('\"b"


def _field(name: str = "value", **extra: Any) -> dict[str, Any]:
    return {"name": name, "type": "uint8", "default": None, "min": None, "max": None, "unit": None, "options": None, "fixed": None, "length": None, **extra}


def _command(name: str = "get_level", safety: str = "read_only", parameters: Any = (), fields: Any = None, **extra: Any) -> dict[str, Any]:
    response = None if fields is None else {"fields": list(fields)}
    return {"name": name, "id": 1, "description": None, "tags": [], "safety": safety, "safety_reason": None, "parameters": list(parameters), "response": response, **extra}


def _run(commands: list[dict[str, Any]], calls: str, **spec: Any) -> dict[str, Any]:
    script = f"""{DOM}
{DEVICE_JS}
(async () => {{
currentSpec = {json.dumps({"commands": commands, "multipart": [], "block_transfers": [], **spec})};
isConnected = false; openDevice(currentSpec); isConnected = true;
{calls}
console.log(JSON.stringify(out)); process.exit(0);
}})().catch(e => {{ console.error(e); process.exit(1); }});"""
    assert NODE is not None
    result = subprocess.run([NODE, "-"], input=script, capture_output=True, text=True, encoding="utf-8", timeout=30)
    assert result.returncode == 0, result.stderr
    return json.loads(result.stdout)


LEVEL = [
    _command("get_level", fields=[_field()], tags=["Tank"]),
    _command("set_level", "idempotent", [_field("item", fixed=7), _field(min=0, max=9)], [], tags=["Tank"]),
]


# ------------------------------------------------------------------------------------ protocol text is text


@pytest.mark.parametrize("text", [MARKUP, QUOTES])
@pytest.mark.parametrize(
    "commands",
    [
        lambda t: [_command(t)],
        lambda t: [_command(tags=[t], fields=[_field()])],
        lambda t: [_command(fields=[_field(t), _field("b")])],
        lambda t: [_command(fields=[_field(unit=t)])],
        lambda t: [_command("set_x", "idempotent", [_field(options={"0": t})])],
    ],
    ids=["name", "tag", "field", "unit", "option"],
)
def test_protocol_text_is_shown_unchanged(commands: Any, text: str) -> None:
    result = _run(commands(text), "out.text = byId.itemRows.textContent + byId.groupNav.textContent; out.tags = byId.itemRows.all().map(n => n.tag);")
    plain = lambda t: " ".join(t.replace("_", " ").split()).lower()  # noqa: E731 - names get spaces and a capital
    assert plain(text) in plain(result["text"])
    assert "img" not in result["tags"]


def test_device_replies_and_confirmation_reasons_are_text() -> None:
    commands = [_command("get_name", fields=[_field(type="string")]), _command("erase_all", "destructive", [], [], safety_reason=MARKUP)]
    calls = f"""reply = c => c.body.command === "get_name" ? {{status: 200, body: {{decoded_response: {{value: {json.dumps(MARKUP)}}}}}}} : {{status: 502, body: {{error: {json.dumps(MARKUP)}}}}};
    await press(rows()[0], "Read"); await press(rows()[1], "Erase");
    out.value = rows()[0].all("input")[0].value; out.error = message(rows()[1]); out.asked = asked;"""
    result = _run(commands, calls)
    assert result == {"value": MARKUP, "error": MARKUP, "asked": [f"Erase all. {MARKUP}"]}


# ------------------------------------------------------------------------------------------------- rows


def test_a_read_and_a_write_share_one_row() -> None:
    calls = """const row = rows()[0]; out.rows = rows().length; out.buttons = row.all("button").map(b => b.textContent);
    out.boxes = row.all("input").length; out.name = row.children[0].textContent;
    reply = () => ({status: 200, body: {decoded_response: {value: 5}}});
    await press(row, "Read"); out.read = [row.all("input")[0].value, message(row)];
    row.all("input")[0].value = "6"; reply = () => ({status: 200, body: {decoded_response: {}}});
    await press(row, "Write"); out.written = message(row); out.sent = sent;"""
    result = _run(LEVEL, calls)
    assert (result["rows"], result["name"], result["buttons"], result["boxes"]) == (1, "Level", ["Read", "Write"], 1)
    assert result["read"] == ["5", "Read OK"] and result["written"] == "Written OK"
    assert result["sent"][1] == {"url": "/api/send/a%20b.yaml", "body": {"command": "set_level", "params": {"value": "6"}, "confirm": False}}


def test_an_unread_value_is_never_written() -> None:
    result = _run(LEVEL, 'await press(rows()[0], "Write"); out.message = message(rows()[0]); out.sent = sent;')
    assert result == {"message": "Enter a value first", "sent": []}


def test_a_status_in_the_reply_is_shown_and_not_called_ok() -> None:
    status = _field("status", options={"1": "Refused"})
    commands = [_command("set_level", "idempotent", [_field()], [status])]
    calls = """rows()[0].all("input")[0].value = "1"; reply = () => ({status: 200, body: {decoded_response: {status: 1}}});
    await press(rows()[0], "Write"); out.message = message(rows()[0]);"""
    assert _run(commands, calls)["message"] == "Device replied: Status = Refused"


@pytest.mark.parametrize(
    ("status", "body", "expected"),
    [
        (409, {"detail": "x"}, "Not connected. Choose a port and select CONNECT."),
        (504, {"error": "no response"}, "No reply from the device."),
        (502, {"error": "device refused 'get_level' with NAK: The device is locked."}, "Refused: The device is locked."),
        (502, {"error": "packet 3: device refused 'get_level' with BUSY"}, "packet 3: Refused: BUSY"),
    ],
)
def test_failures_are_in_plain_words(status: int, body: dict[str, Any], expected: str) -> None:
    calls = f'reply = () => ({{status: {status}, body: {json.dumps(body)}}}); await press(rows()[0], "Read"); out.message = message(rows()[0]);'
    assert _run(LEVEL, calls)["message"] == expected


def test_a_change_asks_first_and_cancel_sends_nothing() -> None:
    commands = [_command("erase_log", "destructive", [_field("value", fixed=1)], [], safety_reason="It cannot be recovered.")]
    calls = """answer = "no"; await press(rows()[0], "Erase"); out.cancelled = [message(rows()[0]), sent.length];
    answer = "yes"; await press(rows()[0], "Erase"); out.done = message(rows()[0]); out.asked = asked; out.sent = sent[0].body;"""
    result = _run(commands, calls)
    assert result["cancelled"] == ["Not sent", 0] and result["done"] == "OK"
    assert result["asked"][0] == "Erase log. It cannot be recovered."
    assert result["sent"] == {"command": "erase_log", "params": {}, "confirm": True}


def test_no_reply_is_expected_from_a_device_that_restarts() -> None:
    commands = [_command("restart_device", "destructive", [], [], tags=["ui:restarts"])]
    result = _run(commands, 'reply = () => ({status: 504, body: {}}); await press(rows()[0], "Restart"); out.message = message(rows()[0]);')
    assert result["message"].startswith("Sent. No reply, as expected")


def test_groups_search_and_read_all() -> None:
    commands = [*LEVEL, _command("get_name", fields=[_field()], tags=["Tank", "ui:header"]), _command("get_time", fields=[_field()], tags=["tab:Clock", "action:get", "fieldset:x"]), _command("beep", "idempotent")]
    calls = """out.groups = byId.groupNav.children.map(b => b.children.map(c => c.textContent));
    await readAll(); out.read = sent.map(s => s.body.command);
    byId.itemSearch.value = "time"; showItems(); out.found = rows().map(r => r.children[0].textContent);"""
    result = _run(commands, calls)
    assert result["groups"] == [["Tank", "2"], ["Clock", "1"], ["General", "1"]]
    assert result["read"][0] == "get_level" and "get_name" in result["read"] and "get_time" not in result["read"]
    assert result["found"] == ["Time"]


def test_times_are_shown_and_entered_as_dates() -> None:
    unit = "seconds since 2000-01-01"
    commands = [_command("get_time", fields=[_field(unit=unit)]), _command("set_time", "idempotent", [_field(unit=unit)], [])]
    calls = """reply = () => ({status: 200, body: {decoded_response: {value: 86400}}}); await press(rows()[0], "Read");
    const box = rows()[0].all("input")[0]; out.shown = box.value; box.value = "2000-01-01 00:01:00"; await press(rows()[0], "Write"); out.sent = sent[1].body.params;
    box.value = "soon"; await press(rows()[0], "Write"); out.message = message(rows()[0]);"""
    assert _run(commands, calls) == {"shown": "2000-01-02 00:00:00", "sent": {"value": 60}, "message": "Enter the time as YYYY-MM-DD HH:MM:SS"}


# -------------------------------------------------------------------------------------------- transfers


def test_a_large_item_uploads_and_downloads_with_progress() -> None:
    commands = [_command("get_cert", parameters=[], fields=[_field("packet", type="bytes")]), _command("set_cert", "mutating", [_field("packet", type="bytes")], [])]
    multipart = [{"read": {"commands": ["get_cert"], "packet_param": None}, "write": None}, {"read": None, "write": {"commands": ["set_cert"], "packet_param": "packet"}}]
    calls = """const row = rows()[0]; const p = (n, done) => ({job_id: "t1", done, state: done ? "completed" : "transferring", error: null, data_base64: btoa("hello"),
      progress: {percent_complete: n, bytes_transferred: n, total_bytes: 100, estimated_remaining_seconds: 9}});
    let polls = 0; const seen = [];
    reply = c => { if (c.body) return {status: 200, body: p(0, false)}; polls++; if (polls % 3 === 2) seen.push(row.all("span").map(s => s.textContent).find(t => /%/.test(t))); return {status: 200, body: p(40, polls % 3 === 0)}; };
    out.buttons = row.all("button").map(b => b.textContent); await press(row, "Upload"); out.none = message(row);
    row.all("input")[0].files = [{name: "c.der", arrayBuffer: async () => new Uint8Array([1, 2, 3]).buffer}];
    await press(row, "Upload"); out.up = message(row); out.sent = sent[0]; out.asked = asked;
    await press(row, "Download"); out.down = message(row); out.after = row.all("button").map(b => b.textContent); out.seen = seen;"""
    result = _run(commands, calls, multipart=multipart)
    assert result["buttons"] == ["Download", "Upload"] and result["none"] == "Choose a file first"
    assert result["sent"] == {"url": "/api/device/a%20b.yaml/multipart", "body": {"command": "set_cert", "params": {}, "confirm": True, "data_base64": "AQID"}}
    assert result["asked"] == ["Cert: c.der, 3 bytes. This changes the device."]
    assert result["up"] == "Upload OK, 3 bytes" and result["down"] == "Download OK, 5 bytes"
    assert result["seen"] == ["Uploading 40%, 40 of 100 bytes, about 9 s left", "Downloading 40%, 40 of 100 bytes, about 9 s left"]
    assert "Save as file" in result["after"] and "Cancel" not in result["after"]


# --------------------------------------------------------------------------------- device bar and display


def test_the_device_bar_shows_identity_and_the_device_clock_with_its_time_zone() -> None:
    commands = [
        _command("get_serial", fields=[_field(type="string")], tags=["ui:header"]),
        _command("get_clock", fields=[_field(unit="seconds since 2000-01-01")], tags=["ui:clock"]),
        _command("get_zone_hours", fields=[_field(type="int8")], tags=["ui:utc-offset-hours"]),
        _command("get_zone_minutes", fields=[_field(type="int8")], tags=["ui:utc-offset-minutes"]),
    ]
    calls = """out.before = clockText(0).text;
    const values = {get_serial: "SN1", get_clock: 0, get_zone_hours: -3, get_zone_minutes: 30};
    reply = c => ({status: 200, body: {decoded_response: {value: values[c.body.command]}}});
    await refreshBar(); out.identity = byId.deviceIdentity.textContent; out.clock = byId.deviceClock.textContent;"""
    result = _run(commands, calls)
    assert result["before"].startswith("PC clock 1970-01-01 00:00:00 UTC")
    assert result["identity"] == "SerialSN1"
    assert result["clock"].startswith("Device clock 2000-01-01 00:00:00 UTC, local 1999-12-31 20:30 (UTC-03:30)")
    assert "days behind this PC" in result["clock"]


def test_the_display_page_shows_the_lines_and_sends_short_and_long_presses() -> None:
    commands = [
        _command("get_display", fields=[_field("line_1", type="string"), _field("line_2", type="string")], tags=["ui:lcd"]),
        _command("press_key", "mutating", [_field("key", options={"0": "A", "1": "B"}), _field("press", options={"0": "Short", "1": "Long"})], [], tags=["ui:button"]),
    ]
    calls = """reply = c => ({status: 200, body: {decoded_response: c.body.command === "get_display" ? {line_1: "Hi ", line_2: " 12"} : {}}});
    out.hidden = byId.displayTab.hidden; const [a, b] = byId.lcdKeys.children; const wait = ms => new Promise(r => setTimeout(r, ms));
    const key = b.children[0]; await key.fire("pointerdown"); await key.fire("pointerup"); await key.fire("click"); await wait(20);
    const hold = a.children[0]; await hold.fire("pointerdown"); await wait(1100); await hold.fire("pointerup"); await hold.fire("click"); await wait(20);
    out.sent = sent.filter(s => s.body.command === "press_key").map(s => s.body.params); out.lcd = byId.lcd.textContent; out.message = byId.lcdMessage.textContent; out.rows = rows().length;"""
    result = _run(commands, calls)
    assert result["hidden"] is False and result["lcd"] == "Hi \n 12"
    assert result["sent"] == [{"key": "1", "press": "0"}, {"key": "0", "press": "1"}]
    assert result["message"] == "Button A, long press: OK" and result["rows"] == 1


def test_a_destructive_command_cannot_become_a_display_key() -> None:
    commands = [_command("get_display", fields=[_field()], tags=["ui:lcd"]), _command("press_key", "destructive", [_field(options={"0": "A"})], [], tags=["ui:button"])]
    assert _run(commands, "out.keys = byId.lcdKeys.children.length;") == {"keys": 0}


def test_each_of_several_values_has_its_unit_in_its_label() -> None:
    commands = [_command("get_air", fields=[_field("temperature", unit="C"), _field("humidity", unit="%")])]
    result = _run(commands, 'out.labels = rows()[0].all("label").map(l => l.textContent); out.loose = rows()[0].all("span").map(s => s.textContent);')
    assert result["labels"] == ["Temperature (C)", "Humidity (%)"] and "%" not in result["loose"]


def test_common_abbreviations_keep_their_capitals() -> None:
    names = ["get_co2_limit", "get_ip_address", "get_wifi_name", "get_video"]
    result = _run([_command(n, fields=[_field()]) for n in names], "out.names = rows().map(r => r.children[0].textContent);")
    assert result["names"] == ["CO2 limit", "IP address", "Wi-Fi name", "Video"]
