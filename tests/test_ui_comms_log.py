"""Tests for the web Comms Streamer log, run on the page's own JavaScript in Node."""

from __future__ import annotations

import json
import re
import shutil
import subprocess
from typing import Any

import pytest
from fastapi.testclient import TestClient
from omniuart.ui.app import app

NODE = shutil.which("node")

pytestmark = pytest.mark.skipif(NODE is None, reason="Node.js is not installed")

# The small part of the DOM the log uses. There is deliberately no HTML parser: assigning
# ``innerHTML`` throws, because device data must never be treated as markup.
DOM = """
class Node {
  constructor(tag, text) { this.tag = tag; this.text = text; this.className = ""; this.children = []; }
  get textContent() { return this.tag ? this.children.map(c => c.textContent).join("") : this.text; }
  set textContent(value) { this.children = value === "" ? [] : [new Node(null, String(value))]; }
  set innerHTML(value) { throw new Error("innerHTML must not be used for device data"); }
  _nodes(items) { return items.map(i => i instanceof Node ? i : new Node(null, String(i))); }
  append(...items) { this.children.push(...this._nodes(items)); }
  appendChild(item) { this.append(item); return item; }
  prepend(...items) { this.children.unshift(...this._nodes(items)); }
}
const log = new Node("pre");
log.textContent = "Waiting for serial traffic...";
const document = {
  getElementById: () => log,
  createElement: tag => new Node(tag),
  createTextNode: text => new Node(null, text),
};
const ws = null;
function elements(node) {
  return node.children.flatMap(c => c.tag ? [{tag: c.tag, cls: c.className, text: c.textContent}, ...elements(c)] : []);
}
"""


def _function(page: str, name: str) -> str:
    match = re.search(rf"^    function {name}\(.*?^    }}$", page, re.DOTALL | re.MULTILINE)
    assert match, f"{name} not found in the page"
    return match.group(0)


def _run(calls: str) -> dict[str, Any]:
    page = TestClient(app).get("/").text
    script = "\n".join(
        [
            DOM,
            _function(page, "appendCommsEvent"),
            _function(page, "clearCommsLog"),
            calls,
            "console.log(JSON.stringify({text: log.textContent, elements: elements(log)}));",
        ]
    )
    assert NODE is not None
    result = subprocess.run([NODE, "-"], input=script, capture_output=True, text=True, encoding="utf-8", timeout=30)
    assert result.returncode == 0, result.stderr
    return json.loads(result.stdout)


def _event(direction: str, name: str, **fields: Any) -> str:
    event = {"timestamp": 0, "direction": direction, "command_name": name, "raw_hex": "AA 01", "decoded_fields": fields}
    return f"appendCommsEvent({json.dumps(event)});"


def test_direction_is_shown_as_a_badge_element() -> None:
    result = _run(_event("tx", "ping") + _event("rx", "ping", ok=1))
    badges = [(e["cls"], e["text"]) for e in result["elements"] if e["tag"] == "span"]
    assert badges == [("badge-rx", "RX"), ("badge-tx", "TX")]
    assert "<span" not in result["text"]


def test_newest_event_comes_first() -> None:
    lines = _run(_event("tx", "first") + _event("rx", "second", ok=1))["text"].splitlines()
    assert lines == [
        '00:00:00.000 RX [second] HEX: AA 01 | DECODED: {"ok":1}',
        "00:00:00.000 TX [first] HEX: AA 01 | DECODED: {}",
        "Waiting for serial traffic...",
    ]


def test_markup_from_the_device_stays_text() -> None:
    markup = "<img src=x onerror=alert(1)>"
    result = _run(_event("rx", markup, value=markup))
    assert result["text"].count(markup) == 2
    assert "img" not in [e["tag"] for e in result["elements"]]


def test_clear_log_removes_every_event() -> None:
    result = _run(_event("tx", "ping") + "clearCommsLog();")
    assert result == {"text": "", "elements": []}
