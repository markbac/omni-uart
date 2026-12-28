"""Protocol file text must reach the web UI as text, never as markup or script.

These tests run the page's own JavaScript in Node.
"""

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

# The small part of the DOM the command cards and the tag tree use. There is deliberately no HTML
# parser: assigning non-empty ``innerHTML`` throws, because protocol text must never become markup.
DOM = """
class Node {
  constructor(tag, text) { this.tag = tag; this.text = text; this.children = []; this.style = {}; this.on = {}; }
  get textContent() { return this.tag ? this.children.map(c => c.textContent).join("") : this.text; }
  set textContent(value) { this.children = value === "" ? [] : [new Node(null, String(value))]; }
  get innerHTML() { throw new Error("innerHTML must not be used for protocol text"); }
  set innerHTML(value) { if (value !== "") throw new Error("innerHTML must not be used for protocol text"); this.children = []; }
  _nodes(items) { return items.map(i => i instanceof Node ? i : new Node(null, String(i))); }
  append(...items) { this.children.push(...this._nodes(items)); }
  appendChild(item) { this.append(item); return item; }
  replaceChildren(...items) { this.children = this._nodes(items); }
  addEventListener(name, handler) { this.on[name] = handler; }
  setAttribute(name, value) { if (/^on/i.test(name)) throw new Error("inline handler " + name); this[name] = String(value); }
  all(tag) { return this.children.flatMap(c => c.tag ? [...(!tag || c.tag === tag ? [c] : []), ...c.all(tag)] : []); }
  querySelectorAll(selector) { const tags = selector.split(",").map(s => s.trim()); return this.all().filter(n => tags.includes(n.tag)); }
}
const byId = {allCommandsGrid: new Node("div"), tagTreeMenu: new Node("div")};
const grid = byId.allCommandsGrid, tree = byId.tagTreeMenu;
const document = {
  getElementById: id => byId[id],
  createElement: tag => new Node(tag),
  createTextNode: text => new Node(null, text),
};
const switchWorkspace = () => {};
const currentProtoId = "proto.yaml";
const sent = [];
const fetch = async (url, options) => { sent.push(JSON.parse(options.body)); return {status: 200, json: async () => ({status: "success"})}; };
let currentSpec = null;
const out = {};
"""

FUNCTIONS = (
    "renderTagTree",
    "filterByTagPath",
    "getDiscriminatorBadge",
    "renderCommands",
    "renderFormField",
    "sendCommand",
)

MARKUP = '<img src=x onerror="window.__xss=1">'
QUOTES = "a');window.__xss=1;('\"b"


def _run(commands: list[dict[str, Any]], calls: str) -> dict[str, Any]:
    page = TestClient(app).get("/").text
    source = []
    for name in FUNCTIONS:
        match = re.search(
            rf"^    (?:async )?function {name}\(.*?^    }}$", page, re.DOTALL | re.MULTILINE
        )
        assert match, f"{name} not found in the page"
        source.append(match.group(0))
    script = "\n".join(
        [
            DOM,
            *source,
            f"const commands = {json.dumps(commands)};",
            "currentSpec = {commands};",
            "(async () => {",
            calls,
            "console.log(JSON.stringify(out));",
            "})().catch(e => { console.error(e); process.exit(1); });",
        ]
    )
    assert NODE is not None
    result = subprocess.run(
        [NODE, "-"], input=script, capture_output=True, text=True, encoding="utf-8", timeout=30
    )
    assert result.returncode == 0, result.stderr
    return json.loads(result.stdout)


def _command(name: str = "ping", **extra: Any) -> dict[str, Any]:
    return {"name": name, "id": 1, "description": None, "tags": [], "parameters": [], **extra}


def _param(name: str = "p", **extra: Any) -> dict[str, Any]:
    return {
        "name": name,
        "type": "uint8",
        "default": None,
        "min": None,
        "max": None,
        "unit": None,
        "options": None,
        **extra,
    }


@pytest.mark.parametrize("text", [MARKUP, QUOTES])
@pytest.mark.parametrize(
    "command",
    [
        lambda t: _command(t),
        lambda t: _command(description=t),
        lambda t: _command(id=t),
        lambda t: _command(parameters=[_param(t)]),
        lambda t: _command(parameters=[_param(unit=t)]),
        lambda t: _command(parameters=[_param(unit=t, min=0, max=9)]),
        lambda t: _command(parameters=[_param(t, type="bool")]),
        lambda t: _command(parameters=[_param(options={"0": t})]),
        lambda t: _command(parameters=[_param(options={t: "On"})]),
    ],
    ids=[
        "name",
        "description",
        "id",
        "param",
        "unit",
        "slider-unit",
        "bool-param",
        "option-label",
        "option-key",
    ],
)
def test_command_card_shows_protocol_text_unchanged(command: Any, text: str) -> None:
    result = _run(
        [command(text)],
        "renderCommands('allCommandsGrid', commands); out.text = grid.textContent; out.tags = grid.all().map(n => n.tag);",
    )
    assert text in result["text"]
    assert "img" not in result["tags"]


def test_default_text_stays_in_the_input_value() -> None:
    commands = [_command(parameters=[_param(type="string", default=f'">{MARKUP}')])]
    result = _run(
        commands,
        "renderCommands('allCommandsGrid', commands); out.value = grid.all('input')[0].value;",
    )
    assert result == {"value": f'">{MARKUP}'}


@pytest.mark.parametrize("tag", [MARKUP, QUOTES, "it's"])
def test_tag_tree_shows_and_filters_by_any_tag(tag: str) -> None:
    commands = [_command("wanted", tags=[tag]), _command("other", tags=["z"])]
    calls = """
    renderTagTree(commands);
    out.text = tree.textContent;
    out.tags = tree.all().map(n => n.tag);
    tree.all('span')[0].on.click();
    out.shown = grid.all('h4').map(n => n.textContent);
    """
    result = _run(commands, calls)
    assert tag in result["text"]
    assert "img" not in result["tags"]
    assert result["shown"] == ["wanted ID: 0x01"]


def test_nested_tags_filter_by_full_path() -> None:
    commands = [_command("one", tags=["radio/tx"]), _command("two", tags=["radio/rx"])]
    calls = """
    renderTagTree(commands);
    const items = tree.all('span');
    out.labels = items.map(n => n.textContent);
    items[2].on.click();
    out.shown = grid.all('h4').map(n => n.textContent);
    """
    result = _run(commands, calls)
    assert result["labels"] == ["📁 radio (0)", "📁 tx (1)", "📁 rx (1)"]
    assert result["shown"] == ["two ID: 0x01"]


@pytest.mark.parametrize("name", ["set_mode", QUOTES])
def test_send_button_sends_the_values_of_its_own_card(name: str) -> None:
    parameters = [
        _param("level", min=0, max=9, default=3),
        _param("on", type="bool", default=True),
        _param("mode", options={"0": "Off", "1": "On"}),
        _param("label", type="string", default="x"),
    ]
    calls = """
    renderCommands('allCommandsGrid', commands);
    const card = grid.children[1];
    const [level, on, label] = card.all('input');
    out.level = [level.type, level.min, level.max, level.value, card.all('output')[0].textContent];
    out.options = card.all('option').map(o => [o.value, o.textContent]);
    level.type = 'range'; level.value = '7';
    card.all('select')[0].value = '1';
    await card.all('button')[0].on.click();
    out.sent = sent;
    out.responses = grid.all('pre').map(p => p.textContent);
    """
    result = _run([_command("other"), _command(name, parameters=parameters)], calls)
    assert [str(v) for v in result["level"]] == ["range", "0", "9", "3", "3"]
    assert result["options"] == [["0", "0: Off"], ["1", "1: On"]]
    assert result["sent"] == [
        {
            "command": name,
            "params": {"level": "7", "on": True, "mode": "1", "label": "x"},
            "confirm": False,
        }
    ]
    assert result["responses"][0] == "Response payload..."
    assert '"status": "success"' in result["responses"][1]
