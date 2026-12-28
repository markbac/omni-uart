"""The Device and Display pages of the web UI, and the device bar shown above every page.

The page is built from the protocol alone: commands that read and write the same thing share one row,
grouped by their tags. Protocol text is only ever set as text, so markup in a protocol file cannot run.

Reserved tags (all start with ``ui:`` and are never shown as groups) mark commands with a special place:

* ``ui:header``: a read whose value is always shown in the device bar.
* ``ui:clock``: the read and write of the device clock (UTC), which runs in the device bar.
* ``ui:utc-offset-hours`` and ``ui:utc-offset-minutes``: reads that give the device's time zone.
* ``ui:lcd`` (or ``widget:lcd_matrix``): a read whose response fields are the lines of the device's display.
* ``ui:button``: presses a device button. The first parameter selects the button and the second one the
  press (its first option is short and its second one long).
* ``ui:restarts``: the device restarts instead of answering, so no reply is expected.
* ``ui:text``: a large item that can also be typed as text.
"""

from __future__ import annotations

DEVICE_CSS = """
    .device-bar { display: flex; flex-wrap: wrap; gap: 0.25rem 1.5rem; align-items: baseline; padding: 0.5rem 1.5rem; background: var(--card-bg); border-bottom: 1px solid var(--border); font-size: 0.9rem; position: sticky; top: 0; z-index: 5; }
    .device-bar dl { display: contents; }
    .device-bar div { display: flex; gap: 0.4rem; }
    .device-bar dt { color: var(--muted); }
    .device-bar dd { margin: 0; font-weight: 600; }
    .device-clock { margin-left: auto; font-variant-numeric: tabular-nums; }
    .device-layout { display: grid; grid-template-columns: 220px minmax(0, 1fr); gap: 1.5rem; }
    .group-nav { display: flex; flex-direction: column; gap: 2px; }
    .group-nav button { display: flex; justify-content: space-between; gap: 0.5rem; text-align: left; padding: 0.5rem 0.75rem; background: transparent; color: var(--text); border: 0; border-radius: 6px; cursor: pointer; font: inherit; }
    .group-nav button[aria-current=true] { background: var(--card-bg); color: var(--accent-text); font-weight: 600; }
    .group-nav .count, .muted { color: var(--muted); }
    .device-head { display: flex; flex-wrap: wrap; align-items: center; gap: 0.75rem; margin-bottom: 0.5rem; }
    .device-head h3 { margin: 0; flex: 1; }
    .item-row { display: grid; grid-template-columns: minmax(130px, 240px) minmax(0, 1fr) 96px 96px; gap: 0.25rem 0.75rem; align-items: center; padding: 0.6rem 0; border-top: 1px solid var(--border); }
    .item-box { display: flex; flex-wrap: wrap; align-items: center; gap: 0.5rem; min-width: 0; }
    .item-box label { display: flex; flex: 1 1 150px; flex-direction: column; font-size: 0.8rem; color: var(--muted); min-width: 0; }
    .item-box input, .item-box select, .item-box textarea { flex: 1 1 120px; min-width: 0; width: 100%; box-sizing: border-box; font-size: 0.95rem; }
    .item-box label > input, .item-box label > select, .item-box label > textarea { flex: none; }
    .item-box input[readonly] { background: transparent; border-style: dashed; }
    .item-box input[type=file] { border: 0; padding: 0.25rem 0; background: transparent; }
    .item-message { grid-column: 2 / 5; font-size: 0.85rem; overflow-wrap: anywhere; }
    .item-message:empty, .item-progress:empty { display: none; }
    .item-message.good { color: var(--good); }
    .item-message.bad { color: var(--bad); }
    .item-progress { grid-column: 2 / 5; display: flex; flex-wrap: wrap; align-items: center; gap: 0.5rem; font-size: 0.85rem; }
    .item-progress progress { flex: 1 1 160px; height: 10px; accent-color: var(--accent); }
    .item-progress pre { flex-basis: 100%; }
    .row-btn { padding: 0.5rem 0.75rem; border: 1px solid var(--border); border-radius: 6px; background: var(--card-bg); color: var(--text); font: inherit; font-weight: 600; cursor: pointer; }
    .row-btn:hover:not(:disabled) { border-color: var(--accent); }
    .row-btn.danger { color: var(--bad); }
    .row-btn:disabled { opacity: 0.5; cursor: default; }
    :focus-visible { outline: 2px solid var(--accent); outline-offset: 2px; }
    dialog.ask { max-width: 420px; border: 1px solid var(--border); border-radius: 10px; background: var(--card-bg); color: var(--text); padding: 1.25rem; }
    dialog.ask::backdrop { background: rgba(0, 0, 0, 0.55); }
    dialog.ask h3 { margin-top: 0; }
    dialog.ask form { display: flex; justify-content: flex-end; gap: 0.5rem; margin: 0; }
    .meter { max-width: 460px; margin: 0 auto; padding: 1.5rem; border-radius: 16px; border: 1px solid var(--border); background: var(--card-bg); }
    .lcd { background: #b9c9a3; color: #1c2417; border-radius: 6px; padding: 0.9rem 1rem; font: 600 clamp(1.1rem, 5vw, 1.7rem)/1.5 ui-monospace, Consolas, monospace; white-space: pre; overflow: hidden; min-height: 3em; }
    .keys { display: flex; justify-content: center; gap: 2.5rem; margin: 1.25rem 0; }
    .keys > div { display: flex; flex-direction: column; align-items: center; gap: 0.6rem; }
    .key { width: 76px; height: 76px; border-radius: 50%; border: 2px solid var(--border); background: var(--field-bg); color: var(--text); font-size: 1.5rem; font-weight: 700; cursor: pointer; touch-action: none; user-select: none; }
    .key.held { border-color: var(--accent); transform: scale(0.96); }
    @media (max-width: 720px) {
      .device-layout { grid-template-columns: minmax(0, 1fr); }
      .group-nav { flex-direction: row; overflow-x: auto; }
      .group-nav button { white-space: nowrap; }
      .item-row { grid-template-columns: 1fr 1fr; }
      .item-row > .item-name, .item-box, .item-message, .item-progress { grid-column: 1 / -1; }
      .device-clock { margin-left: 0; }
      .workspace-nav { overflow-x: auto; padding: 0.5rem 1rem; }
      .workspace-nav .nav-tab { white-space: nowrap; }
      .workspace-panel { padding: 1rem; }
    }
"""

DEVICE_BAR = """
  <div class="device-bar" aria-label="Device">
    <dl id="deviceIdentity"></dl>
    <span id="deviceClock" class="device-clock"></span>
  </div>
"""

DEVICE_PANELS = """
    <!-- Device: one row per item, grouped by function -->
    <div id="panel-device" class="workspace-panel active">
      <div class="device-layout">
        <nav id="groupNav" class="group-nav" aria-label="Functions"></nav>
        <section>
          <div class="device-head">
            <h3 id="groupTitle">Device</h3>
            <input id="itemSearch" type="search" placeholder="Find an item" aria-label="Find an item" oninput="showItems()">
            <button id="readAllBtn" class="row-btn" onclick="readAll()">Read all</button>
          </div>
          <div id="itemRows"></div>
        </section>
      </div>
      <div id="deviceSay" role="status" style="position:absolute; width:1px; height:1px; overflow:hidden; clip-path:inset(50%);"></div>
    </div>

    <!-- Display: the device's own screen and buttons -->
    <div id="panel-display" class="workspace-panel">
      <div class="meter">
        <div id="lcd" class="lcd" role="img" aria-label="Device display"></div>
        <div id="lcdKeys" class="keys"></div>
        <div class="item-box">
          <button class="row-btn" onclick="readDisplay()">Read display</button>
          <label style="flex-direction:row; align-items:center; gap:0.5rem;"><input id="lcdAuto" type="checkbox" style="flex:none; width:auto;"> Update every second</label>
        </div>
        <p id="lcdMessage" class="item-message" role="status"></p>
        <p id="lcdHint" class="muted" style="font-size:0.85rem;"></p>
      </div>
    </div>

    <dialog id="askDialog" class="ask" aria-labelledby="askTitle">
      <h3 id="askTitle">Are you sure?</h3>
      <p id="askText"></p>
      <form method="dialog"><button class="row-btn" value="no" autofocus>Cancel</button><button id="askYes" class="row-btn danger" value="yes">Yes</button></form>
    </dialog>
"""

DEVICE_JS = r"""
    const READ_VERBS = ["get", "read", "query"];
    const WRITE_VERBS = ["set", "write"];
    const ACTION_VERBS = ["activate", "allow", "apply", "begin", "calibrate", "check", "clear", "close", "create", "delete", "disable", "enable", "end", "erase", "format", "install", "lock", "log", "open", "press", "push", "reboot", "recheck", "reset", "restart", "run", "save", "start", "stop", "sync", "test", "toggle", "trigger", "unlock", "update"];
    const LONG_PRESS_MS = 1000;
    const dev = {items: [], rows: new Map(), group: null, transfer: null, clock: null, offset: {}, epoch: 0};

    function el(tag, className, text) {
      const node = document.createElement(tag);
      if (className) node.className = className;
      if (text !== undefined && text !== null) node.textContent = String(text);
      return node;
    }

    function words(name) {
      const text = String(name).replace(/[_\s]+/g, " ").trim()
        .replace(/\bpm2 5\b/gi, "PM2.5").replace(/\bnox\b/gi, "NOx").replace(/\bwifi\b/gi, "Wi-Fi")
        .replace(/\b(co2|voc|pm\d+|ip|id|usb|led|cpu)\b/gi, t => t.toUpperCase());
      return text.charAt(0).toUpperCase() + text.slice(1);
    }

    function hasTag(cmd, tag) { return Boolean(cmd && (cmd.tags || []).includes(tag)); }

    // One item per thing the device holds: get_x and set_x become one row with a Read and a Write button.
    function buildItems(spec) {
      const transfers = {};
      (spec.multipart || []).forEach(m => ["read", "write"].forEach(d => (m[d] ? m[d].commands : []).forEach(c => { transfers[c] = d; })));
      (spec.block_transfers || []).forEach(b => { transfers[b.command] = b.direction; });
      const items = [];
      const byKey = new Map();
      spec.commands.forEach(cmd => {
        const found = String(cmd.name).match(/^([a-z]+)[_ ]+(.+)$/i);
        const verb = found ? found[1].toLowerCase() : "";
        const kind = READ_VERBS.includes(verb) ? "read" : WRITE_VERBS.includes(verb) ? "write" : null;
        const groups = (cmd.tags || []).filter(t => !/^(ui|action|fieldset|widget):/.test(t)).map(t => t.replace(/^tab:/, ""));
        if (groups.length === 0) groups.push("General");
        let item = kind ? byKey.get(found[2].toLowerCase()) : null;
        if (!item || item[kind]) {
          item = {name: words(kind ? found[2] : cmd.name), groups: [], read: null, write: null, action: null, large: false};
          items.push(item);
          if (kind && !byKey.has(found[2].toLowerCase())) byKey.set(found[2].toLowerCase(), item);
        }
        groups.forEach(g => { if (!item.groups.includes(g)) item.groups.push(g); });
        if (transfers[cmd.name]) item.large = true;
        if (kind) item[kind] = cmd;
        else if (transfers[cmd.name]) item[transfers[cmd.name]] = cmd;
        else if (cmd.safety === "read_only" && cmd.response && cmd.response.fields.length > 0) item.read = cmd;
        else { item.action = cmd; item.verb = ACTION_VERBS.includes(verb) ? words(verb) : "Send"; }
      });
      return items;
    }

    function openFields(cmd) { return cmd ? cmd.parameters.filter(p => p.fixed === null || p.fixed === undefined) : []; }

    // ---- values

    function epochOf(field) {
      const found = /^seconds since (\d{4}-\d{2}-\d{2})/.exec(field.unit || "");
      return found ? Date.parse(found[1] + "T00:00:00Z") : null;
    }

    function utcText(ms) { return new Date(ms).toISOString().slice(0, 19).replace("T", " "); }

    function shown(field, value) {
      if (value === null || value === undefined) return "";
      const epoch = epochOf(field);
      if (epoch !== null) return utcText(epoch + Number(value) * 1000);
      if (field.options && field.options[value] !== undefined) return field.options[value];
      if (typeof value === "boolean") return value ? "On" : "Off";
      if (typeof value === "number" && !Number.isInteger(value)) return String(Number(value.toPrecision(7)));
      return typeof value === "object" ? JSON.stringify(value) : String(value);
    }

    // A control for one field: {field, node, set(value), get()}; get() throws an Error with a plain message.
    function makeControl(field, editable) {
      let input;
      const choices = field.options ? Object.entries(field.options) : field.type === "bool" ? [["true", "On"], ["false", "Off"]] : null;
      if (choices && editable) {
        input = el("select");
        const none = el("option", "", "Not read");
        none.value = "";
        input.append(none);
        choices.forEach(([value, label]) => { const o = el("option", "", label); o.value = value; input.append(o); });
      } else {
        input = el("input");
        input.type = "text";
        input.readOnly = !editable;
        input.placeholder = "Not read";
        if (editable && epochOf(field) !== null) input.placeholder = "YYYY-MM-DD HH:MM:SS (UTC)";
        else if (editable && field.type === "bytes") input.placeholder = field.length ? `${field.length} bytes, hex` : "Hex bytes";
        else if (editable && field.min !== null && field.max !== null && field.min !== undefined && field.max !== undefined) input.placeholder = `${field.min} to ${field.max}`;
        if (editable && field.type === "string" && field.length) input.maxLength = field.length;
      }
      let touched = false;
      input.addEventListener("input", () => { touched = true; });
      const control = {
        field, input,
        set(value) {
          touched = true;
          input.value = choices && editable ? String(value) : shown(field, value);
          if (choices && editable && input.value !== String(value)) {
            const other = el("option", "", `Unknown (${value})`);
            other.value = String(value);
            input.append(other);
            input.value = String(value);
          }
        },
        get() {
          const text = input.value;
          if (text === "" && !(field.type === "string" && touched)) throw new Error(choices ? "Choose a value first" : "Enter a value first");
          if (field.type === "bool") return text === "true";
          const epoch = epochOf(field);
          if (epoch !== null) {
            const ms = Date.parse(text.trim().replace(" ", "T") + "Z");
            if (Number.isNaN(ms)) throw new Error("Enter the time as YYYY-MM-DD HH:MM:SS");
            return Math.round((ms - epoch) / 1000);
          }
          return text;
        },
      };
      if (field.default !== null && field.default !== undefined) control.initial = () => control.set(field.default);
      return control;
    }

    // ---- sending

    function plainError(status, data) {
      if (status === 409) return "Not connected. Choose a port and select CONNECT.";
      if (status === 504) return "No reply from the device.";
      const text = String(data.error || (typeof data.detail === "string" ? data.detail : JSON.stringify(data.detail || data)));
      const refused = /^(.*?)device refused '[^']*' with ([^:]+)(?:: (.*))?$/s.exec(text);
      if (refused) return `${refused[1]}Refused: ${refused[3] || refused[2]}`;
      const plain = text.replace(/^Parameter '[^']*' /, "");
      return plain.charAt(0).toUpperCase() + plain.slice(1);
    }

    async function postJson(url, body) {
      try {
        const res = await fetch(url, {method: "POST", headers: {"Content-Type": "application/json"}, body: JSON.stringify(body)});
        return {status: res.status, ok: res.status < 400, data: await res.json().catch(() => ({}))};
      } catch (err) {
        return {status: 0, ok: false, data: {error: "The OmniUART server does not answer."}};
      }
    }

    function askFirst(cmd, name, verb) {
      const dialog = document.getElementById("askDialog");
      document.getElementById("askText").textContent = `${name}. ${cmd.safety_reason || "This changes the device."}`;
      document.getElementById("askYes").textContent = `Yes, ${verb.toLowerCase()}`;
      dialog.returnValue = "no";
      dialog.showModal();
      return new Promise(resolve => dialog.addEventListener("close", () => resolve(dialog.returnValue === "yes"), {once: true}));
    }

    function needsAsking(cmd) { return cmd.safety === "mutating" || cmd.safety === "destructive"; }

    async function sendPlain(cmd, params, confirmed) {
      return postJson(`/api/send/${encodeURIComponent(currentProtoId)}`, {command: cmd.name, params, confirm: confirmed});
    }

    // ---- one row

    function makeRow(item) {
      const row = el("div", "item-row");
      const title = el("span", "item-name", item.name);
      const box = el("div", "item-box");
      const message = el("div", "item-message");
      const progress = el("div", "item-progress");
      const cmds = [item.read, item.write, item.action].filter(Boolean);
      title.title = cmds.map(c => [c.name, c.description].filter(Boolean).join(": ")).join("\n");
      const view = {item, row, message, controls: {ask: [], value: [], extra: []}};

      const say = (text, tone) => {
        message.className = "item-message" + (tone ? " " + tone : "");
        message.textContent = text;
        const live = document.getElementById("deviceSay");
        if (live) live.textContent = `${item.name}: ${text}`;
      };
      const control = (field, editable, caption) => {
        const c = makeControl(field, editable), unit = epochOf(field) !== null ? "UTC" : field.unit;
        c.input.setAttribute("aria-label", caption ? `${item.name}, ${caption}` : item.name);
        if (caption) { const l = el("label", "", unit ? `${caption} (${unit})` : caption); l.append(c.input); box.append(l); }
        else box.append(c.input);
        if (unit && !caption) box.append(el("span", "muted", unit));
        return c;
      };
      const button = (text, danger, handler) => {
        const b = el("button", "row-btn" + (danger ? " danger" : ""), text);
        b.setAttribute("aria-label", `${text}: ${item.name}`);
        b.addEventListener("click", async () => {
          if (dev.transfer) { say("A file transfer is running. Wait for it, or cancel it.", "bad"); return; }
          b.disabled = true;
          try { await handler(); } catch (err) { say(err.message, "bad"); } finally { b.disabled = false; }
        });
        return b;
      };
      const collect = controls => Object.fromEntries(controls.map(c => [c.field.name, c.get()]));
      row.append(title, box);

      if (item.large) { largeRow(view, {box, progress, say, button}); row.append(message, progress); return view; }

      const writer = item.write || item.action;
      const readParams = openFields(item.read);
      const writeFields = openFields(writer);
      const askNames = readParams.map(p => p.name);
      const several = readParams.length + writeFields.length > 1;
      const values = writeFields.filter(p => !askNames.includes(p.name));
      const readOnly = item.read && item.read.response ? item.read.response.fields.filter(f => !askNames.includes(f.name) && !item.read.parameters.some(p => p.name === f.name)) : [];
      const single = values.length === 1 && readOnly.length === 1;
      const extra = single ? [] : readOnly.filter(f => !values.some(v => v.name === f.name));
      view.controls.ask = readParams.map(p => control(p, true, words(p.name)));
      view.controls.value = values.map(p => control(p, true, several || extra.length ? words(p.name) : ""));
      view.controls.extra = extra.map(f => control(f, false, extra.length + values.length + readParams.length > 1 ? words(f.name) : ""));
      view.controls.ask.concat(item.read ? [] : view.controls.value).forEach(c => c.initial && c.initial());
      if (box.children.length === 0 && !item.action) box.append(el("span", "muted", "No data"));

      view.show = fields => {
        if (single) view.controls.value[0].set(fields[readOnly[0].name]);
        else view.controls.value.concat(view.controls.extra).forEach(c => { if (c.field.name in fields) c.set(fields[c.field.name]); });
      };
      if (item.read) {
        view.read = async () => {
          say("Reading...");
          if (needsAsking(item.read) && !(await askFirst(item.read, item.name, "Read"))) { say("Not sent"); return false; }
          const r = await sendPlain(item.read, collect(view.controls.ask), needsAsking(item.read));
          if (!r.ok) { say(plainError(r.status, r.data), "bad"); return false; }
          view.show(r.data.decoded_response || {});
          noteValue(item, r.data.decoded_response || {});
          say("Read OK", "good");
          return true;
        };
        view.readButton = button("Read", false, view.read);
      }
      if (writer) {
        const verb = item.write ? "Write" : item.verb;
        view.write = async () => {
          const params = collect(view.controls.ask.filter(c => writeFields.some(p => p.name === c.field.name)).concat(view.controls.value));
          if (needsAsking(writer) && !(await askFirst(writer, item.name, verb))) { say("Not sent"); return; }
          say("Sending...");
          const r = await sendPlain(writer, params, needsAsking(writer));
          if (!r.ok) {
            if (r.status === 504 && hasTag(writer, "ui:restarts")) { say("Sent. No reply, as expected when the device restarts.", "good"); setTimeout(refreshBar, 3000); return; }
            say(plainError(r.status, r.data), "bad");
            return;
          }
          const echoed = writer.parameters.map(p => p.name);
          const reply = Object.entries(r.data.decoded_response || {}).filter(([k]) => !echoed.includes(k));
          const spec = name => (writer.response ? writer.response.fields : []).find(f => f.name === name) || {};
          if (!writer.response) say("Sent. This command has no reply.");
          else if (reply.length) say("Device replied: " + reply.map(([k, v]) => `${words(k)} = ${shown(spec(k), v)}`).join(", "));
          else say(item.write ? "Written OK" : "OK", "good");
          if (hasTag(item.read, "ui:header") || (item.read && isBarItem(item))) refreshBar();
        };
        view.writeButton = button(verb, writer.safety === "destructive", view.write);
      }
      row.append(view.readButton || el("span"), view.writeButton || el("span"), message);
      if (hasTag(item.read, "ui:clock") && item.write && single) {
        const now = button("Use PC time", false, async () => {
          view.controls.value[0].set(Math.round((Date.now() - epochOf(values[0])) / 1000));
          await view.write();
        });
        box.append(now);
      }
      return view;
    }

    // A large item (certificate, firmware image, log): choose a file to upload, or download it, with progress.
    function largeRow(view, {box, progress, say, button}) {
      const item = view.item;
      const ask = [];
      let file = null, text = null;
      const carriers = new Set(["packet"]);
      (currentSpec.multipart || []).forEach(m => { if (m.write) carriers.add(m.write.packet_param); if (m.read && m.read.packet_param) carriers.add(m.read.packet_param); });
      (currentSpec.block_transfers || []).forEach(b => { carriers.add(b.offset_param); carriers.add(b.data_param); });
      openFields(item.write || item.read).filter(p => !carriers.has(p.name)).forEach(p => {
        const c = makeControl(p, true);
        const l = el("label", "", words(p.name));
        l.append(c.input); box.append(l); ask.push(c);
        if (c.initial) c.initial();
      });
      if (item.write && (hasTag(item.write, "ui:text") || hasTag(item.read, "ui:text"))) {
        text = el("input"); text.type = "text"; text.placeholder = "Text to send (\\r for Enter), or choose a file";
        text.setAttribute("aria-label", `${item.name}, text`);
        box.append(text);
      }
      if (item.write) {
        file = el("input"); file.type = "file";
        file.setAttribute("aria-label", `${item.name}, file to upload`);
        box.append(file);
      }

      const start = async (cmd, bytes) => {
        const body = {command: cmd.name, params: Object.fromEntries(ask.map(c => [c.field.name, c.get()])), confirm: needsAsking(cmd)};
        if (bytes) body.data_base64 = toBase64(bytes);
        const base = `/api/device/${encodeURIComponent(currentProtoId)}`;
        const label = bytes ? "Uploading" : "Downloading";
        const bar = el("progress"); bar.max = 100; bar.value = 0;
        bar.setAttribute("aria-label", `${label} ${item.name}`);
        const status = el("span", "", `${label}...`);
        const cancel = el("button", "row-btn", "Cancel");
        say("");
        progress.replaceChildren(bar, status, cancel);
        dev.transfer = item;
        try {
          const first = await postJson(`${base}/multipart`, body);
          if (!first.ok) throw new Error(plainError(first.status, first.data));
          let job = first.data;
          cancel.addEventListener("click", () => { cancel.disabled = true; postJson(`${base}/transfer/${job.job_id}/cancel`, {}); });
          while (!job.done) {
            await new Promise(r => setTimeout(r, 250));
            job = await (await fetch(`${base}/transfer/${job.job_id}`)).json();
            const p = job.progress;
            bar.value = p.percent_complete;
            const left = p.estimated_remaining_seconds > 1 ? `, about ${duration(p.estimated_remaining_seconds)} left` : "";
            status.textContent = `${label} ${Math.floor(p.percent_complete)}%, ${p.bytes_transferred.toLocaleString("en")} of ${p.total_bytes.toLocaleString("en")} bytes${left}`;
          }
          progress.replaceChildren();
          if (job.state === "cancelled") { say("Cancelled", "bad"); return; }
          if (job.error || job.state === "failed") throw new Error(plainError(502, {error: job.error || "The transfer failed"}));
          if (bytes) { say(`Upload OK, ${bytes.length.toLocaleString("en")} bytes`, "good"); return; }
          const data = fromBase64(job.data_base64 || "");
          say(`Download OK, ${data.length.toLocaleString("en")} bytes`, "good");
          const save = el("button", "row-btn", "Save as file");
          save.addEventListener("click", () => {
            const link = el("a"); link.href = URL.createObjectURL(new Blob([data]));
            link.download = item.name.replace(/[^\w.-]+/g, "_") + ".bin"; link.click(); URL.revokeObjectURL(link.href);
          });
          progress.append(save);
          const readable = printable(data);
          if (readable) progress.append(el("pre", "response-box", readable));
        } finally {
          if (progress.children[0] === bar) progress.replaceChildren();
          dev.transfer = null;
        }
      };
      if (item.read) view.readButton = button("Download", false, async () => {
        if (needsAsking(item.read) && !(await askFirst(item.read, item.name, "Download"))) return;
        await start(item.read, null);
      });
      if (item.write) view.writeButton = button("Upload", item.write.safety === "destructive", async () => {
        const chosen = file.files && file.files[0];
        const bytes = chosen ? new Uint8Array(await chosen.arrayBuffer())
          : text && text.value ? new TextEncoder().encode(text.value.replace(/\\r/g, "\r").replace(/\\n/g, "\n")) : null;
        if (!bytes) throw new Error("Choose a file first");
        if (bytes.length === 0) throw new Error("The file is empty");
        const what = `${item.name}: ${chosen ? chosen.name : "text"}, ${bytes.length.toLocaleString("en")} bytes`;
        if (needsAsking(item.write) && !(await askFirst(item.write, what, "Upload"))) { say("Not sent"); return; }
        await start(item.write, bytes);
      });
      view.row.append(view.readButton || el("span"), view.writeButton || el("span"));
    }

    function duration(seconds) { return seconds < 90 ? `${Math.round(seconds)} s` : seconds < 5400 ? `${Math.round(seconds / 60)} min` : seconds < 172800 ? `${Math.round(seconds / 3600)} h` : `${Math.round(seconds / 86400)} days`; }

    function toBase64(bytes) {
      let out = "";
      for (let i = 0; i < bytes.length; i += 8192) out += String.fromCharCode(...bytes.subarray(i, i + 8192));
      return btoa(out);
    }

    function fromBase64(text) { return Uint8Array.from(atob(text), c => c.charCodeAt(0)); }

    function printable(data) {
      const text = new TextDecoder().decode(data.subarray(0, 4000));
      if (!data.length || /[^\x09\x0a\x0d\x20-\x7e]/.test(text)) return "";
      return data.length > 4000 ? text + "\n(first 4,000 bytes; save the file to see all of it)" : text;
    }

    // ---- groups and rows

    function rowFor(item) {
      if (!dev.rows.has(item)) dev.rows.set(item, makeRow(item));
      return dev.rows.get(item);
    }

    function visibleItems() {
      const text = document.getElementById("itemSearch").value.trim().toLowerCase();
      const all = dev.items.filter(i => !hasTag(i.action, "ui:button"));
      return text ? all.filter(i => [i.name, i.read && i.read.name, i.write && i.write.name].some(n => n && n.toLowerCase().includes(text))) : all.filter(i => i.groups.includes(dev.group));
    }

    function showGroups() {
      const counts = new Map();
      dev.items.filter(i => !hasTag(i.action, "ui:button")).forEach(i => i.groups.forEach(g => counts.set(g, (counts.get(g) || 0) + 1)));
      if (!counts.has(dev.group)) dev.group = counts.keys().next().value || null;
      document.getElementById("groupNav").replaceChildren(...[...counts].map(([group, count]) => {
        const b = el("button");
        b.append(el("span", "", words(group.replaceAll("/", " / "))), el("span", "count", count));
        b.setAttribute("aria-current", String(group === dev.group));
        b.addEventListener("click", () => { dev.group = group; document.getElementById("itemSearch").value = ""; showGroups(); });
        return b;
      }));
      showItems();
    }

    function showItems() {
      const searching = document.getElementById("itemSearch").value.trim() !== "";
      const items = visibleItems();
      document.getElementById("groupTitle").textContent = searching ? `Search results (${items.length})` : words((dev.group || "Device").replaceAll("/", " / "));
      document.getElementById("itemRows").replaceChildren(...(items.length ? items.map(i => rowFor(i).row) : [el("p", "muted", searching ? "No item has this name." : "This protocol has no commands.")]));
      document.getElementById("readAllBtn").disabled = !items.some(canReadAll);
    }

    function canReadAll(item) { return Boolean(item.read && !item.large && item.read.safety === "read_only" && openFields(item.read).length === 0); }

    async function readAll() {
      const button = document.getElementById("readAllBtn");
      const items = visibleItems().filter(canReadAll);
      const proto = currentProtoId;
      button.disabled = true;
      try {
        for (let i = 0; i < items.length && currentProtoId === proto && isConnected && !dev.transfer; i++) {
          button.textContent = `Reading ${i + 1} of ${items.length}`;
          await rowFor(items[i]).read();
        }
        if (!isConnected && items.length) rowFor(items[0]).message.textContent = plainError(409, {});
      } finally {
        button.textContent = "Read all";
        button.disabled = false;
      }
    }

    // ---- device bar: identity and clock, on every page

    function barItems() {
      const tagged = dev.items.filter(i => hasTag(i.read, "ui:header"));
      if (tagged.length) return tagged;
      return dev.items.filter(i => canReadAll(i) && i.read.response && i.read.response.fields.length === 1 && /serial|version|model|device id/i.test(i.name)).slice(0, 5);
    }

    function isBarItem(item) {
      return barItems().includes(item) || ["ui:clock", "ui:utc-offset-hours", "ui:utc-offset-minutes"].some(t => hasTag(item.read, t));
    }

    function noteValue(item, fields) {
      const field = item.read.response.fields.find(f => f.name in fields && !item.read.parameters.some(p => p.name === f.name));
      if (!field) return;
      const value = fields[field.name];
      if (hasTag(item.read, "ui:clock") && epochOf(field) !== null) dev.clock = {drift: epochOf(field) + Number(value) * 1000 - Date.now()};
      if (hasTag(item.read, "ui:utc-offset-hours")) dev.offset.hours = Number(value);
      if (hasTag(item.read, "ui:utc-offset-minutes")) dev.offset.minutes = Number(value);
      if (barItems().includes(item)) { item.barValue = shown(field, value) || "(empty)"; showIdentity(); }
      showClock();
    }

    function showIdentity() {
      document.getElementById("deviceIdentity").replaceChildren(...barItems().map(i => {
        const pair = el("div");
        pair.append(el("dt", "", i.name), el("dd", "", i.barValue || (isConnected ? "Not read" : "-")));
        return pair;
      }));
    }

    function zoneText(minutes) {
      const size = Math.abs(minutes);
      return `UTC${minutes < 0 ? "-" : "+"}${String(Math.floor(size / 60)).padStart(2, "0")}:${String(size % 60).padStart(2, "0")}`;
    }

    // The device's own clock when it has been read; otherwise the PC's, and the label says which.
    function clockText(now) {
      const {hours, minutes} = dev.offset;
      const known = hours !== undefined || minutes !== undefined;
      const zone = known ? (hours || 0) * 60 + ((hours || 0) < 0 && minutes > 0 ? -minutes : minutes || 0) : -new Date(now).getTimezoneOffset();
      const utc = now + (dev.clock ? dev.clock.drift : 0);
      const off = dev.clock ? Math.round(dev.clock.drift / 1000) : 0;
      return {
        text: `${dev.clock ? "Device clock" : "PC clock"} ${utcText(utc)} UTC, local ${utcText(utc + zone * 60000).slice(0, 16)} (${zoneText(zone)})` + (Math.abs(off) > 2 ? `, ${duration(Math.abs(off))} ${off > 0 ? "ahead of" : "behind"} this PC` : ""),
        title: known ? "Local time uses the device's time zone, without daylight saving." : "Local time uses this PC's time zone.",
      };
    }

    function showClock() {
      const node = document.getElementById("deviceClock");
      const {text, title} = clockText(Date.now());
      node.textContent = text;
      node.title = title;
    }

    async function refreshBar() {
      const proto = currentProtoId;
      if (!isConnected || dev.barBusy) return;
      dev.barBusy = true;
      try {
        for (const item of dev.items.filter(i => i.read && isBarItem(i))) {
          if (!isConnected || dev.transfer || currentProtoId !== proto) return;
          const r = await sendPlain(item.read, {}, false);
          if (currentProtoId !== proto) return;
          if (r.ok) { noteValue(item, r.data.decoded_response || {}); rowFor(item).show(r.data.decoded_response || {}); }
          else if (r.status === 409) return;
          else if (hasTag(item.read, "ui:clock")) { dev.clock = null; showClock(); }
          else if (barItems().includes(item)) { item.barValue = "No reply"; showIdentity(); }
        }
      } finally { dev.barBusy = false; }
    }

    function forgetDevice() {
      dev.clock = null;
      dev.offset = {};
      dev.items.forEach(i => { i.barValue = null; });
      dev.rows.clear();
      showIdentity();
      showClock();
      showGroups();
      showDisplayPage();
    }

    // ---- the device's own display and buttons

    function displayCommands() {
      return {
        lcd: (currentSpec ? currentSpec.commands : []).find(c => c.safety === "read_only" && (hasTag(c, "ui:lcd") || hasTag(c, "widget:lcd_matrix"))),
        press: (currentSpec ? currentSpec.commands : []).find(c => hasTag(c, "ui:button") && c.safety !== "destructive"),
      };
    }

    function sayDisplay(text, tone) {
      const node = document.getElementById("lcdMessage");
      node.className = "item-message" + (tone ? " " + tone : "");
      node.textContent = text;
    }

    function showDisplayPage() {
      const {lcd, press} = displayCommands();
      document.getElementById("displayTab").hidden = !lcd;
      if (!lcd && document.getElementById("panel-display").classList.contains("active")) switchWorkspace("device");
      document.getElementById("lcd").textContent = "";
      sayDisplay("");
      const [which, how] = press ? openFields(press) : [];
      const keys = which && which.options ? Object.entries(which.options) : [];
      document.getElementById("lcdHint").textContent = keys.length ? `Click a key for a short press, or hold it for 1 second for a long press. ${press.description || ""}` : "This device has no command to press its buttons.";
      document.getElementById("lcdKeys").replaceChildren(...keys.map(([value, label]) => {
        const wrap = el("div");
        const key = el("button", "key", label);
        key.setAttribute("aria-label", `Button ${label}, short press`);
        const long = el("button", "row-btn", "Long press");
        long.setAttribute("aria-label", `Button ${label}, long press`);
        const styles = how && how.options ? Object.keys(how.options) : [];
        const send = isLong => pressButton(press, {[which.name]: value, ...(how ? {[how.name]: styles[isLong ? 1 : 0]} : {})}, label, isLong);
        let timer = null, held = false;
        const release = () => { clearTimeout(timer); timer = null; key.classList.remove("held"); };
        key.addEventListener("pointerdown", () => {
          held = false;
          key.classList.add("held");
          if (styles.length > 1) timer = setTimeout(() => { held = true; release(); send(true); }, LONG_PRESS_MS);
        });
        ["pointerup", "pointerleave", "pointercancel"].forEach(n => key.addEventListener(n, release));
        key.addEventListener("click", () => { if (!held) send(false); held = false; });
        long.addEventListener("click", () => send(true));
        wrap.append(key);
        if (styles.length > 1) wrap.append(long);
        return wrap;
      }));
    }

    async function pressButton(cmd, params, label, isLong) {
      if (dev.transfer) { sayDisplay("A file transfer is running. Wait for it, or cancel it.", "bad"); return; }
      // Pressing the key on the screen is the confirmation.
      const r = await sendPlain(cmd, params, true);
      const what = `Button ${label}, ${isLong ? "long" : "short"} press`;
      if (!r.ok) { sayDisplay(`${what}: ${plainError(r.status, r.data)}`, "bad"); return; }
      if (await readDisplay()) sayDisplay(`${what}: OK`, "good");
    }

    async function readDisplay() {
      const {lcd} = displayCommands();
      if (!lcd || dev.displayBusy) return false;
      if (dev.transfer) { sayDisplay("A file transfer is running. Wait for it, or cancel it.", "bad"); return false; }
      dev.displayBusy = true;
      try {
        const r = await sendPlain(lcd, {}, false);
        if (!r.ok) { document.getElementById("lcdAuto").checked = false; sayDisplay(plainError(r.status, r.data), "bad"); return false; }
        const fields = r.data.decoded_response || {};
        document.getElementById("lcd").textContent = lcd.response.fields.filter(f => f.name in fields && !lcd.parameters.some(p => p.name === f.name)).map(f => shown(f, fields[f.name])).join("\n");
        sayDisplay("Read OK", "good");
        return true;
      } finally { dev.displayBusy = false; }
    }

    function deviceTick() {
      showClock();
      const visible = document.getElementById("panel-display").classList.contains("active");
      if (visible && isConnected && !dev.transfer && document.getElementById("lcdAuto").checked) readDisplay();
      dev.ticks = (dev.ticks || 0) + 1;
      if (dev.ticks % 60 === 0 && !document.hidden && dev.clock) refreshBar();
    }

    function openDevice(spec) {
      dev.items = buildItems(spec);
      dev.group = null;
      document.getElementById("itemSearch").value = "";
      forgetDevice();
      refreshBar();
    }
"""
