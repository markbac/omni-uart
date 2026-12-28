"""Single-Page Application HTML/CSS/JS Template View Provider for OmniUART Web UI."""

from __future__ import annotations

from omniuart.ui.device_page import DEVICE_BAR, DEVICE_CSS, DEVICE_JS, DEVICE_PANELS


def get_index_html() -> str:
    """Return the single-page HTML/CSS/JS application template."""
    return _PAGE.replace("/*DEVICE_CSS*/", DEVICE_CSS).replace("<!--DEVICE_BAR-->", DEVICE_BAR).replace("<!--DEVICE_PANELS-->", DEVICE_PANELS).replace("/*DEVICE_JS*/", DEVICE_JS)


_PAGE = """<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>OmniUART Dynamic Tag-Based Web UI Workspace</title>
  <style>
    :root {
      --bg-color: #0f172a;
      --card-bg: #1e293b;
      --accent: #38bdf8;
      --accent-hover: #0284c7;
      --text: #f8fafc;
      --border: #334155;
      --success: #16a34a;
      --field-bg: #0f172a;
      --muted: #94a3b8;
      --accent-text: #38bdf8;
      --good: #4ade80;
      --bad: #fca5a5;
    }
    body {
      margin: 0;
      font-family: system-ui, -apple-system, sans-serif;
      background: var(--bg-color);
      color: var(--text);
    }
    #linkSettings { font-size: 0.8rem; max-width: 22rem; }
    header {
      padding: 0.75rem 1.5rem;
      background: var(--card-bg);
      border-bottom: 1px solid var(--border);
      display: flex;
      justify-content: space-between;
      align-items: center;
      flex-wrap: wrap;
      gap: 1rem;
    }
    .connection-bar {
      display: flex;
      gap: 0.5rem;
      align-items: center;
      background: var(--bg-color);
      padding: 4px 12px;
      flex-wrap: wrap;
      border-radius: 6px;
      border: 1px solid var(--border);
    }
    .workspace-nav {
      display: flex;
      gap: 0.25rem;
      background: var(--bg-color);
      padding: 0.5rem 1.5rem;
      border-bottom: 1px solid var(--border);
    }
    .nav-tab {
      padding: 0.5rem 1rem;
      border-radius: 6px;
      background: transparent;
      color: var(--text);
      border: 1px solid transparent;
      cursor: pointer;
      font-weight: 600;
    }
    .nav-tab.active {
      background: var(--card-bg);
      color: var(--accent-text);
      border-color: var(--border);
    }
    .workspace-panel {
      display: none;
      padding: 1.5rem;
    }
    .workspace-panel.active {
      display: block;
    }
    .card {
      background: var(--card-bg);
      padding: 1.25rem;
      border-radius: 8px;
      border: 1px solid var(--border);
    }
    input, select {
      padding: 0.5rem;
      background: var(--field-bg);
      border: 1px solid var(--border);
      color: var(--text);
      border-radius: 4px;
    }
    button.send-btn {
      padding: 0.6rem 1rem;
      background: var(--accent);
      border: none;
      color: #000;
      font-weight: bold;
      border-radius: 4px;
      cursor: pointer;
    }
    button.send-btn:hover {
      background: var(--accent-hover);
    }
    pre.response-box {
      background: #000;
      padding: 0.75rem;
      border-radius: 6px;
      color: #34d399;
      overflow-x: auto;
      max-height: 400px;
    }
    body.light-theme {
      --bg-color: #f8fafc;
      --card-bg: #ffffff;
      --text: #0f172a;
      --border: #cbd5e1;
      --field-bg: #ffffff;
      --muted: #475569;
      --accent-text: #0369a1;
      --good: #15803d;
      --bad: #b91c1c;
    }
    body.compact-mode .card {
      padding: 0.5rem;
      margin-bottom: 0.5rem;
    }
    body.compact-mode pre.response-box {
      max-height: 250px;
      font-size: 0.85rem;
    }
    .badge-tx { background: #0284c7; color: #fff; padding: 2px 6px; border-radius: 4px; font-weight: bold; }
    .badge-rx { background: #16a34a; color: #fff; padding: 2px 6px; border-radius: 4px; font-weight: bold; }
/*DEVICE_CSS*/  </style>
</head>
<body>
  <header>
    <div style="display: flex; flex-wrap: wrap; align-items: center; gap: 0.5rem 1rem;">
      <h2 style="margin: 0;">⚡ OmniUART Control Workbench</h2>
      <button onclick="document.body.classList.toggle('light-theme')" style="background:var(--card-bg); border:1px solid var(--border); color:var(--text); padding:5px 10px; border-radius:4px; cursor:pointer;">🌓 Theme</button>
      <button onclick="document.body.classList.toggle('compact-mode')" style="background:var(--card-bg); border:1px solid var(--border); color:var(--text); padding:5px 10px; border-radius:4px; cursor:pointer;">↕️ Compact</button>
      <label>Protocol: </label>
      <select id="protocolSelect" aria-label="Protocol" style="max-width: 260px;" onchange="loadProtocol(this.value)"></select>
      <button title="Live device console for this protocol" onclick="window.open('/dashboard/' + encodeURIComponent(currentProtoId), '_blank')" style="background:var(--card-bg); border:1px solid var(--border); color:var(--text); padding:5px 10px; border-radius:4px; cursor:pointer;">🎛 Device console</button>
      <button title="Visual Device UI designer for this protocol" onclick="window.open('/designer/' + encodeURIComponent(currentProtoId), '_blank')" style="background:var(--card-bg); border:1px solid var(--border); color:var(--text); padding:5px 10px; border-radius:4px; cursor:pointer;">✏️ UI designer</button>
    </div>

    <!-- Serial Port Connection Toolbar -->
    <div class="connection-bar">
      <span>🔌 Serial Port:</span>
      <select id="portSelect" aria-label="Serial port" onchange="choosePort(this)"></select>
      <select id="baudSelect" aria-label="Baud rate">
        <option value="9600">9600 bps</option>
        <option value="115200" selected>115200 bps</option>
        <option value="230400">230400 bps</option>
        <option value="921600">921600 bps</option>
      </select>
      <label title="Refuse every command not marked safety: read_only"><input type="checkbox" id="readOnlyCheck"> Read-only</label>
      <button id="connectBtn" class="send-btn" onclick="toggleSerialConnect()">CONNECT</button>
      <span id="linkSettings" role="status"></span>
    </div>
  </header>

  <!--DEVICE_BAR-->

  <!-- Top Workspace Navigation -->
  <div class="workspace-nav">
    <button class="nav-tab active" onclick="switchWorkspace('device')">🎚 Device</button>
    <button id="displayTab" class="nav-tab" onclick="switchWorkspace('display')" hidden>📟 Display</button>
    <button class="nav-tab" onclick="switchWorkspace('telemetry')">📈 Telemetry Plotter</button>
    <button class="nav-tab" onclick="switchWorkspace('scripts')">📜 Script Runner</button>
    <button class="nav-tab" onclick="switchWorkspace('comms')">📡 Comms Streamer</button>
  </div>

  <!-- Workspace Panels -->
  <main>
<!--DEVICE_PANELS-->
    <!-- Telemetry: Live Telemetry Line Plotter -->
    <div id="panel-telemetry" class="workspace-panel">
      <div class="card">
        <h3>📈 Live Real-Time Telemetry Line Plotter</h3>
        <p>Real-time line charts plotting numeric parameter streams over time:</p>
        <div style="display:flex; gap: 1rem; align-items: center; margin-bottom: 1rem;">
          <label>Field Stream: </label>
          <select id="telemetryFieldSelect"></select>
          <button class="send-btn" onclick="clearTelemetryPlot()">Clear Plot</button>
        </div>
        <canvas id="telemetryCanvas" width="900" height="350" style="background:#000; border-radius:6px; width:100%; border:1px solid var(--border);"></canvas>
      </div>
    </div>

    <!-- Scripts: Interactive Script Runner -->
    <div id="panel-scripts" class="workspace-panel">
      <div class="card">
        <h3>📜 Interactive Automation Script Runner</h3>
        <p>Select declarative test sequence script (<code>script.schema.json</code>) to run automated regression suite:</p>
        <div style="display:flex; gap: 1rem; align-items: center; margin-bottom: 1rem;">
          <label>Select Script: </label>
          <select id="scriptSelect"></select>
          <button class="send-btn" onclick="runSelectedScript()">🚀 Run Automated Sequence</button>
        </div>
        <pre id="scriptOutput" class="response-box">Select script and click Run Automated Sequence...</pre>
      </div>
    </div>

    <!-- Comms: Comms Panel Streamer -->
    <div id="panel-comms" class="workspace-panel">
      <div class="card">
        <h3>📡 Real-Time Comms Traffic Monitor (WebSocket 60 FPS)</h3>
        <p>Live TX/RX packet events, hexadecimal dumps, and decoded trees:</p>
        <div style="margin-bottom: 0.5rem;">
          <button onclick="clearCommsLog()" style="background:#ef4444; color:#fff; border:none; padding:4px 8px; border-radius:4px; cursor:pointer;">Clear Log</button>
          <span id="wsStatus" style="margin-left:10px; color:#38bdf8;">Connecting...</span>
        </div>
        <pre id="commsLog" class="response-box" style="height: 500px;">Waiting for serial traffic...</pre>
      </div>
    </div>
  </main>

  <script>
    let currentProtoId = "";
    let currentSpec = null;
    let ws = null;
    let isConnected = false;
    let link = {};
    let plotData = [];

    function connectWebSocket() {
      const protocol = window.location.protocol === "https:" ? "wss:" : "ws:";
      const wsUrl = `${protocol}//${window.location.host}/ws/serial`;
      ws = new WebSocket(wsUrl);

      ws.onopen = () => {
        document.getElementById("wsStatus").textContent = "🟢 Live Connected (60 FPS Stream)";
      };

      ws.onmessage = (event) => {
        const data = JSON.parse(event.data);
        if (data.event === "connected") return;
        appendCommsEvent(data);
        if (data.decoded_fields) {
          updateTelemetryPlot(data.decoded_fields);
        }
      };

      ws.onclose = () => {
        document.getElementById("wsStatus").textContent = "🔴 Disconnected - Retrying...";
        setTimeout(connectWebSocket, 2000);
      };
    }

    function appendCommsEvent(event) {
      const log = document.getElementById("commsLog");
      const isTx = event.direction === "tx";
      const badge = document.createElement("span");
      badge.className = isTx ? "badge-tx" : "badge-rx";
      badge.textContent = isTx ? "TX" : "RX";
      const timeStr = new Date(event.timestamp * 1000).toISOString().split("T")[1].slice(0, 12);
      const details = ` [${event.command_name || 'raw'}] HEX: ${event.raw_hex} | DECODED: ${JSON.stringify(event.decoded_fields)}\\n`;
      // Device data is added as text nodes, never as HTML. Newest event first.
      log.prepend(`${timeStr} `, badge, details);
    }

    function clearCommsLog() {
      document.getElementById("commsLog").textContent = "";
      if (ws && ws.readyState === WebSocket.OPEN) {
        ws.send(JSON.stringify({action: "clear"}));
      }
    }

    function switchWorkspace(panelId) {
      document.querySelectorAll(".nav-tab").forEach(t => t.classList.remove("active"));
      document.querySelectorAll(".workspace-panel").forEach(p => p.classList.remove("active"));
      const targetPanel = document.getElementById(`panel-${panelId}`);
      if (targetPanel) targetPanel.classList.add("active");
      const tab = document.querySelector(`.nav-tab[onclick="switchWorkspace('${panelId}')"]`);
      if (tab) tab.classList.add("active");
      if (panelId === "display" && isConnected) readDisplay();
    }

    async function init() {
      connectWebSocket();
      setInterval(deviceTick, 1000);
      await loadSerialPorts();
      await loadScriptList();

      const res = await fetch("/api/protocols");
      const data = await res.json();
      const select = document.getElementById("protocolSelect");
      select.innerHTML = "";
      data.protocols.forEach(p => {
        const opt = document.createElement("option");
        opt.value = p.filename;
        opt.textContent = `${p.name} (v${p.version})`;
        select.appendChild(opt);
      });
      if (data.protocols.length > 0) {
        const wanted = new URLSearchParams(window.location.search).get("protocol");
        const found = data.protocols.find(p => wanted && [p.filename, p.filename.replace(/\\.[^.]+$/, ""), p.name].includes(wanted));
        select.value = (found || data.protocols[0]).filename;
        await loadProtocol(select.value);
      }
    }

    async function loadSerialPorts() {
      const res = await fetch("/api/serial/ports");
      const data = await res.json();
      const select = document.getElementById("portSelect");
      select.innerHTML = "";
      data.ports.forEach(p => {
        const opt = document.createElement("option");
        opt.value = p;
        opt.textContent = p;
        select.appendChild(opt);
      });
      const virtual = document.createElement("option");
      virtual.value = data.virtual_port;
      virtual.textContent = "virtual (SIMULATED device)";
      select.appendChild(virtual);
      const other = document.createElement("option");
      other.value = "other";
      other.textContent = "Other address...";
      select.appendChild(other);
      showConnection((await (await fetch("/api/serial/status")).json()).connection);
    }

    function choosePort(select) {
      if (select.value !== "other") return;
      const address = prompt("Port name or address, for example socket://192.168.1.20:4001");
      if (address) selectValue("portSelect", address.trim(), address.trim());
      else select.selectedIndex = 0;
    }

    function selectValue(id, value, label) {
      const select = document.getElementById(id);
      if (![...select.options].some(o => o.value === String(value))) {
        const opt = document.createElement("option");
        opt.value = value;
        opt.textContent = label;
        select.appendChild(opt);
      }
      select.value = value;
    }

    function serialText(baud, s) {
      const flow = {hardware: " RTS/CTS", software: " XON/XOFF"}[s.flow_control.toLowerCase()] || "";
      return `${baud} ${s.bytesize}${s.parity[0].toUpperCase()}${s.stopbits}${flow}${s.rs485_rts_mode ? " RS-485" : ""}`;
    }

    // An open link keeps its settings when another protocol is selected, so say when that protocol needs others.
    function showLinkSettings() {
      const label = document.getElementById("linkSettings");
      const used = isConnected && !link.simulated ? serialText(link.baudrate, link) : "";
      const config = currentSpec && currentSpec.serial_config;
      const needed = used && config && link.protocol !== currentProtoId ? serialText(config.baudrate, config) : used;
      label.textContent = used === needed ? used : `⚠ Port is open at ${used}, but this protocol uses ${needed}. Disconnect and connect again to change it.`;
      label.style.color = used === needed ? "" : "#f59e0b";
    }

    // The link belongs to the server, so a reloaded page shows the link that is already open.
    function showConnection(state) {
      const openedFor = link.protocol, wasConnected = isConnected;
      link = state;
      isConnected = state.connected;
      const btn = document.getElementById("connectBtn");
      btn.textContent = isConnected ? "DISCONNECT" : "CONNECT";
      btn.style.background = isConnected ? "#ef4444" : "var(--accent)";
      if (isConnected) {
        selectValue("portSelect", state.port, state.port);
        selectValue("baudSelect", state.baudrate, `${state.baudrate} bps`);
        document.getElementById("readOnlyCheck").checked = state.read_only;
      } else if (wasConnected && openedFor !== currentProtoId && currentSpec && currentSpec.serial_config) {
        const baud = currentSpec.serial_config.baudrate;  // the next link is for the protocol now selected
        selectValue("baudSelect", baud, `${baud} bps`);
      }
      showLinkSettings();
    }

    async function toggleSerialConnect() {
      const port = document.getElementById("portSelect").value;
      const baud = parseInt(document.getElementById("baudSelect").value);
      const res = isConnected
        ? await fetch("/api/serial/disconnect", {method: "POST"})
        : await fetch("/api/serial/connect", {
            method: "POST",
            headers: {"Content-Type": "application/json"},
            body: JSON.stringify({port: port, baudrate: baud, rts: true, dtr: true, read_only: document.getElementById("readOnlyCheck").checked, protocol: currentProtoId})
          });
      if (!res.ok) {
        const err = await res.json().catch(() => ({}));
        alert(`Serial ${isConnected ? "disconnect" : "connect"} failed: ${JSON.stringify(err.detail || err)}`);
        return;
      }
      const data = await res.json();
      showConnection(data.connection);
      forgetDevice();
      refreshBar();
    }

    async function loadScriptList() {
      const res = await fetch("/api/scripts");
      const data = await res.json();
      const select = document.getElementById("scriptSelect");
      select.innerHTML = "";
      data.scripts.forEach(s => {
        const opt = document.createElement("option");
        opt.value = s.name;
        opt.textContent = s.filename;
        select.appendChild(opt);
      });
    }

    async function runSelectedScript() {
      const scriptName = document.getElementById("scriptSelect").value;
      const out = document.getElementById("scriptOutput");
      out.textContent = `Executing automated sequence script '${scriptName}'...`;
      const res = await fetch(`/api/script/run/${scriptName}`, {method: "POST"});
      const data = await res.json();
      out.textContent = JSON.stringify(data, null, 2);
    }

    async function loadProtocol(protoId) {
      currentProtoId = protoId;
      const res = await fetch(`/api/protocol/${encodeURIComponent(protoId)}`);
      const data = await res.json();
      if (!res.ok) { alert(`Cannot open this protocol: ${data.detail}`); return; }
      currentSpec = data.spec;

      const baud = currentSpec.serial_config && currentSpec.serial_config.baudrate;
      if (baud && !isConnected) selectValue("baudSelect", baud, `${baud} bps`);
      showLinkSettings();
      fillTelemetryFields();
      openDevice(currentSpec);
    }

    function fillTelemetryFields() {
      const names = new Map();
      [...currentSpec.commands.map(c => c.response), ...(currentSpec.telemetry || [])].forEach(m => (m && m.fields || []).forEach(f => {
        if (/^(u?int|float)/.test(f.type) && (f.fixed === null || f.fixed === undefined)) names.set(f.name, f.unit ? `${f.name} (${f.unit})` : f.name);
      }));
      document.getElementById("telemetryFieldSelect").replaceChildren(...[...names].map(([name, label]) => {
        const opt = document.createElement("option");
        opt.value = name;
        opt.textContent = label;
        return opt;
      }));
      clearTelemetryPlot();
    }

/*DEVICE_JS*/

    function updateTelemetryPlot(fields) {
      const selectedField = document.getElementById("telemetryFieldSelect").value;
      if (fields[selectedField] !== undefined) {
        plotData.push(fields[selectedField]);
        if (plotData.length > 50) plotData.shift();
        drawTelemetryCanvas();
      }
    }

    function clearTelemetryPlot() {
      plotData = [];
      drawTelemetryCanvas();
    }

    function drawTelemetryCanvas() {
      const canvas = document.getElementById("telemetryCanvas");
      if (!canvas) return;
      const ctx = canvas.getContext("2d");
      ctx.clearRect(0, 0, canvas.width, canvas.height);
      if (plotData.length < 2) return;

      const minVal = Math.min(...plotData);
      const maxVal = Math.max(...plotData);
      const range = (maxVal - minVal) || 1;

      ctx.beginPath();
      ctx.strokeStyle = "#38bdf8";
      ctx.lineWidth = 2;

      plotData.forEach((val, idx) => {
        const x = (idx / (plotData.length - 1)) * (canvas.width - 40) + 20;
        const y = canvas.height - 20 - ((val - minVal) / range) * (canvas.height - 40);
        if (idx === 0) ctx.moveTo(x, y);
        else ctx.lineTo(x, y);
      });
      ctx.stroke();
    }

    window.onload = init;
  </script>
</body>
</html>"""
