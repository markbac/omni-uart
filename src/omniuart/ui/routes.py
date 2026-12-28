"""FastAPI APIRouter Definition for OmniUART REST & WebSocket Streaming Endpoints."""

from __future__ import annotations

import json
import logging
import time
from pathlib import Path
from typing import Any, Dict, List, Optional, Set, Tuple

from fastapi import APIRouter, HTTPException, WebSocket, WebSocketDisconnect
from fastapi.responses import HTMLResponse, JSONResponse, PlainTextResponse

from omniuart.core.catalog import CatalogManager
from omniuart.core.codec import CodecError
from omniuart.core.models import CommandSpec, ProtocolSpec
from omniuart.core.recorder import SessionRecorder
from omniuart.core.runner import StepStatus
from omniuart.core.session import ExchangeStatus
from omniuart.ui.connection import VIRTUAL_PORT, ConnectionManager, NotConnectedError
from omniuart.ui.device_console import ConsoleRegistry
from omniuart.ui.models import CommandRequest, MultipartRequest, SerialConnectRequest, TransferRequest
from omniuart.ui.views import get_index_html
from omniuart.services import AutomationService, CatalogService, CommandExecutionService, ErrorKind, ServiceError

logger = logging.getLogger(__name__)

router = APIRouter()
catalog = CatalogManager()


def _services() -> CatalogService:
    """Services over the module's catalog (looked up per call, so a replaced catalog takes effect)."""
    return CatalogService(catalog)
recorder = SessionRecorder()
active_connections: Set[WebSocket] = set()

# The single serial link shared by every request
connection = ConnectionManager()

# Live state, recent exchanges and transfers per protocol, behind the device dashboard
consoles = ConsoleRegistry()


async def broadcast_packet(packet_data: Dict[str, Any]) -> None:
    """Broadcast raw/decoded packet event to all connected WebSocket UI clients."""
    text = json.dumps(packet_data, default=str)  # before the loop: a bad event must not look like a closed page
    disconnected = set()
    for ws in list(active_connections):
        try:
            await ws.send_text(text)
        except Exception:
            disconnected.add(ws)
    active_connections.difference_update(disconnected)


@router.websocket("/ws/serial")
async def websocket_serial_stream(websocket: WebSocket) -> None:
    """Bidirectional WebSocket streaming endpoint for 60 FPS traffic monitor & telemetry control."""
    await websocket.accept()
    active_connections.add(websocket)
    try:
        await websocket.send_json({
            "event": "connected",
            "message": "Connected to OmniUART WebSocket Serial Stream",
            "timestamp": time.time(),
        })
        while True:
            raw_text = await websocket.receive_text()
            try:
                msg = json.loads(raw_text)
                if msg.get("action") == "clear":
                    recorder.clear()
                    await websocket.send_json({"event": "cleared"})
            except Exception:
                pass
    except WebSocketDisconnect:
        pass
    finally:
        active_connections.discard(websocket)


@router.get("/api/protocols")
def get_protocols() -> Dict[str, Any]:
    """Return summary of all protocols discovered in definition directories."""
    return _services().summary()


@router.get("/api/protocol/{identifier}")
def get_protocol_spec(identifier: str) -> Dict[str, Any]:
    """Return parsed protocol specification and tag breakdown."""
    spec = _load_protocol(identifier)

    tag_groups: Dict[str, List[str]] = {}
    for cmd in spec.commands:
        tags = cmd.tags if cmd.tags else ["general"]
        for tag in tags:
            tag_groups.setdefault(tag, []).append(cmd.name)

    return {
        "spec": spec.model_dump(),
        "tags": list(tag_groups.keys()),
        "tag_groups": tag_groups,
    }


@router.get("/api/serial/ports")
def list_serial_ports() -> Dict[str, Any]:
    """Enumerate the serial ports present on this machine (never invented), plus the simulated device."""
    from omniuart.core.transport import list_available_ports

    try:
        ports = [p["device"] for p in list_available_ports()]
    except Exception:  # noqa: BLE001 - enumeration can fail on locked-down systems
        ports = []
    return {
        "ports": ports,
        "virtual_port": VIRTUAL_PORT,
        "current": connection.state(),
    }


@router.post("/api/serial/connect")
async def connect_serial(req: SerialConnectRequest) -> Dict[str, Any]:
    """Open the requested serial port (or the labelled simulated device), replacing any open link."""
    serial_config = None
    if req.protocol:
        try:
            chosen = catalog.get_protocol(req.protocol)
            serial_config = chosen.serial_config if chosen is not None else None
        except ValueError:
            pass  # reported below for the virtual device; a real port opens with the default settings
    if req.port == VIRTUAL_PORT:
        try:
            known = bool(req.protocol) and catalog.get_protocol(req.protocol or "") is not None
        except ValueError as exc:
            raise HTTPException(status_code=422, detail=str(exc)) from exc
        if not known:
            raise HTTPException(status_code=422, detail="The virtual device needs a valid 'protocol' to simulate.")
    consoles.connection_lost()  # values read over the previous link are no longer current
    try:
        await connection.connect(req.port, req.baudrate, req.rts, req.dtr, req.read_only, serial_config, req.protocol if serial_config else None)
    except Exception as exc:  # noqa: BLE001 - port missing, busy or not permitted
        raise HTTPException(status_code=400, detail=f"Cannot open port '{req.port}': {exc}") from exc
    return {"status": "success", "connection": connection.state()}


@router.post("/api/serial/disconnect")
async def disconnect_serial() -> Dict[str, Any]:
    """Close the open link. Disconnecting when nothing is open is not an error."""
    await connection.disconnect()
    consoles.connection_lost()
    return {"status": "success", "connection": connection.state()}


@router.get("/api/serial/status")
def serial_status() -> Dict[str, Any]:
    return {"connection": connection.state()}


# HTTP status for a ServiceError, by kind
_HTTP_CODES = {
    ErrorKind.NOT_FOUND: 404,
    ErrorKind.INVALID: 422,
    ErrorKind.BLOCKED: 403,
    ErrorKind.CONFIRMATION_REQUIRED: 428,
    ErrorKind.TRANSPORT: 502,
}


def _http_error(exc: ServiceError) -> HTTPException:
    return HTTPException(status_code=_HTTP_CODES[exc.kind], detail=str(exc))


def _load_protocol(identifier: str) -> ProtocolSpec:
    """Return the named protocol: 404 when there is none, 422 when its file fails to load (#339)."""
    try:
        return _services().get_protocol(identifier)
    except ServiceError as exc:
        raise _http_error(exc) from exc


def _resolve(identifier: str, command: str) -> Tuple[ProtocolSpec, CommandSpec]:
    spec = _load_protocol(identifier)
    try:
        return spec, _services().get_command(spec, command)
    except ServiceError as exc:
        raise _http_error(exc) from exc


async def _publish(events: List[Any]) -> None:
    """Add a request's recorded frames to the shared log and stream them to WebSocket clients."""
    for event in events:
        if event is not None:
            recorder.add_event(event)
            await broadcast_packet(event.model_dump())


def _not_connected(exc: NotConnectedError) -> HTTPException:
    return HTTPException(status_code=409, detail=str(exc))


_FAILURE_CODES = {
    ExchangeStatus.TIMEOUT: 504,
    ExchangeStatus.INVALID_RESPONSE: 502,
    ExchangeStatus.TRANSPORT_ERROR: 502,
    ExchangeStatus.DEVICE_ERROR: 502,
}


@router.post("/api/send/{identifier}")
async def send_command(identifier: str, req: CommandRequest) -> Any:
    """Encode the command, transmit it on the open link and return the decoded device response.

    Failures are real HTTP errors: 404 unknown protocol/command, 409 not connected, 422 invalid
    parameters, 504 no response, 502 invalid response or link failure, 403 command refused by a
    read-only connection, 428 a mutating or destructive command sent without ``confirm: true``.
    """
    spec, cmd = _resolve(identifier, req.command)
    temp = SessionRecorder()
    try:
        async with connection.use(spec, temp) as session:
            exchange = await CommandExecutionService(_services()).send_on(session, cmd, req.params, confirmed=req.confirm)
    except NotConnectedError as exc:
        raise _not_connected(exc) from exc
    except ServiceError as exc:
        if exc.kind is ErrorKind.CONFIRMATION_REQUIRED:
            raise HTTPException(status_code=428, detail=f"{exc}: resend with \"confirm\": true to send it.") from exc
        raise _http_error(exc) from exc
    await _publish(temp.events)
    detail = consoles.get(spec).record(exchange)

    body: Dict[str, Any] = {
        "exchange_id": detail.exchange_id,
        "status": "success" if exchange.ok else "failed",
        "protocol": spec.metadata.name,
        "command": cmd.name,
        "sent_params": req.params,
        "request_hex": exchange.request.hex(" ").upper(),
        "response_hex": exchange.response_bytes.hex(" ").upper(),
        "decoded_response": exchange.fields,
        "latency_ms": round(exchange.latency_ms, 2),
        "simulated": connection.virtual,
    }
    if not exchange.ok:
        body["error"] = exchange.error
        return JSONResponse(status_code=_FAILURE_CODES[exchange.status], content=body)
    return body


@router.get("/api/scripts")
def list_scripts() -> Dict[str, Any]:
    """Return available automated test scripts."""
    script_files = catalog.list_script_files()
    return {
        "scripts": [
            {
                "name": f.stem,
                "filename": f.name,
                "path": str(f),
            }
            for f in script_files
        ]
    }


@router.post("/api/script/run/{script_name}")
async def run_script(script_name: str) -> Any:
    """Execute a script with the shared runner and return the real per-step results.

    404 unknown script, 409 not connected, 422 invalid script, 502 link failure. A script whose
    assertions fail returns 200 with ``"status": "FAILED"``.
    """
    try:
        script, spec = AutomationService(_services()).prepare(script_name, allow_path=False)  # catalog names only, never file paths
    except ServiceError as exc:
        raise _http_error(exc) from exc

    temp = SessionRecorder()
    try:
        async with connection.use(spec, temp) as session:
            result = await AutomationService(_services()).run_on(session, script)
    except NotConnectedError as exc:
        raise _not_connected(exc) from exc
    await _publish(temp.events)

    report = result.to_dict()
    counts = {s: sum(1 for step in result.steps if step.status is s) for s in StepStatus}
    body = {
        **report,
        "script": script_name,
        "status": "PASSED" if result.passed else "FAILED",
        "total_steps": len(result.steps),
        "passed_steps": counts[StepStatus.PASSED],
        "failed_steps": counts[StepStatus.FAILED] + counts[StepStatus.ERROR],
        "simulated": connection.virtual,
    }
    if result.exit_code == 3:
        return JSONResponse(status_code=502, content=body)
    if result.exit_code == 2:
        return JSONResponse(status_code=422, content=body)
    return body


@router.get("/api/dashboard/auto-run/{identifier}")
async def dashboard_auto_run(identifier: str) -> Dict[str, Any]:
    """Really run every ``dashboard``-tagged, ``read_only`` command that needs no input and report each outcome.

    A dashboard command that is not marked ``safety: read_only`` is reported as skipped, never sent.
    """
    spec = _load_protocol(identifier)

    dashboard_cmds = [cmd for cmd in spec.commands if "dashboard" in cmd.tags]
    temp = SessionRecorder()
    results: Dict[str, Any] = {}
    try:
        async with connection.use(spec, temp) as session:
            for cmd in dashboard_cmds:
                if not cmd.is_read_only:
                    results[cmd.name] = {"command_id": cmd.id, "status": "SKIPPED", "error": f"not marked safety: read_only (it is {cmd.safety.value})"}
                    continue
                missing = [p.name for p in cmd.parameters if p.default is None]
                if missing:
                    results[cmd.name] = {"command_id": cmd.id, "status": "SKIPPED", "error": f"needs a value for: {', '.join(missing)}"}
                    continue
                try:
                    exchange = await session.send(cmd, {})
                except CodecError as exc:
                    results[cmd.name] = {"command_id": cmd.id, "status": "FAILED", "error": str(exc)}
                    continue
                consoles.get(spec).record(exchange)
                results[cmd.name] = {
                    "command_id": cmd.id,
                    "status": "SUCCESS" if exchange.ok else "FAILED",
                    "response": exchange.fields if exchange.ok else None,
                    "error": exchange.error,
                }
    except NotConnectedError as exc:
        raise _not_connected(exc) from exc
    await _publish(temp.events)

    return {
        "protocol": spec.metadata.name,
        "dashboard_commands_executed": sum(1 for r in results.values() if r["status"] != "SKIPPED"),
        "data": results,
        "simulated": connection.virtual,
    }


@router.get("/api/ports")
def get_available_serial_ports() -> Dict[str, Any]:
    """Scan and return list of detected hardware serial ports."""
    from omniuart.core.transport import list_available_ports
    return {"ports": list_available_ports()}


@router.get("/", response_class=HTMLResponse)
def index() -> str:
    """Serve the single-page Tag-Based Dynamic Web UI application with Workspace Navigation."""
    return get_index_html()


@router.get("/designer", response_class=HTMLResponse)
@router.get("/designer/{identifier}", response_class=HTMLResponse)
def get_designer_view(identifier: Optional[str] = None) -> str:
    """Serve the visual Device UI Designer editor interface (#241)."""
    from omniuart.core.device_ui import DeviceUIStore, find_device_ui
    from omniuart.designer import generate_designer_html

    store = DeviceUIStore()
    if identifier:
        spec = _load_protocol(identifier)
    else:
        proto_files = catalog.list_protocol_files()
        if not proto_files:
            raise HTTPException(status_code=404, detail="No protocols available in catalog for designer")
        spec = _load_protocol(proto_files[0].name)

    return generate_designer_html(spec, find_device_ui(spec, file_stem=Path(identifier or "").stem, store=store))


@router.get("/api/designer/spec/{identifier}")
def get_designer_protocol_spec(identifier: str) -> Dict[str, Any]:
    """Return protocol spec and inferred or stored DeviceUISpec for designer (#241, #242)."""
    from omniuart.core.device_ui import DeviceUIStore, infer_device_ui_from_spec

    spec = _load_protocol(identifier)
    store = DeviceUIStore()
    ui_spec = store.find_for_protocol(spec.metadata.name) or infer_device_ui_from_spec(spec)
    return {
        "protocol": spec.model_dump(),
        "ui_spec": ui_spec.model_dump(),
    }


@router.post("/api/designer/validate")
def validate_designer_spec(payload: Dict[str, Any]) -> Dict[str, Any]:
    """Validate a draft DeviceUISpec against a protocol for compatibility (#241, #242)."""
    from omniuart.core.device_ui import check_protocol_compatibility

    proto_name = payload.get("protocol")
    if not proto_name:
        raise HTTPException(status_code=400, detail="Missing protocol identifier in payload")
    spec = _load_protocol(proto_name)
    report = check_protocol_compatibility(_designer_ui_spec(payload), spec)
    return report.model_dump()


@router.post("/api/designer/save")
def save_designer_spec(payload: Dict[str, Any]) -> Dict[str, Any]:
    """Persist a draft DeviceUISpec to the UI store repository (#241, #242)."""
    from omniuart.core.device_ui import DeviceUIStore, import_device_ui

    ui_spec = _designer_ui_spec(payload)
    fmt = payload.get("format", "yaml")
    try:
        path = DeviceUIStore().save(ui_spec, format=fmt)
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc
    saved = import_device_ui(path.read_text(encoding="utf-8"))
    return {"ok": True, "path": str(path), "filename": path.name, "revision": saved.revision}


@router.post("/api/designer/export", response_class=PlainTextResponse)
def export_designer_spec(payload: Dict[str, Any]) -> str:
    """Return a draft DeviceUISpec as YAML or JSON text (#241, #242)."""
    from omniuart.core.device_ui import export_device_ui

    ui_spec = _designer_ui_spec(payload)
    try:
        return export_device_ui(ui_spec, format=payload.get("format", "yaml"))
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc


@router.post("/api/designer/preview", response_class=HTMLResponse)
def preview_designer_spec(payload: Dict[str, Any]) -> str:
    """Render the device dashboard for a draft DeviceUISpec, so the designer can preview it (#241)."""
    from omniuart.dashboard_generator import generate_device_dashboard_html

    proto_name = payload.get("protocol")
    if not proto_name:
        raise HTTPException(status_code=400, detail="Missing protocol identifier in payload")
    spec = _load_protocol(proto_name)
    return generate_device_dashboard_html(spec, _designer_ui_spec(payload), is_connected=False, api_identifier=proto_name)


def _designer_ui_spec(payload: Dict[str, Any]) -> Any:
    from omniuart.core.device_ui import migrate_ui_spec

    ui_dict = payload.get("ui_spec")
    if not isinstance(ui_dict, dict) or not ui_dict:
        raise HTTPException(status_code=400, detail="Missing ui_spec in payload")
    try:
        return migrate_ui_spec(ui_dict)
    except ValueError as exc:  # pydantic.ValidationError is a ValueError
        raise HTTPException(status_code=422, detail=str(exc)) from exc


@router.get("/api/designer/definitions")
def list_designer_definitions() -> Dict[str, Any]:
    """List all stored Device UI definitions (#242)."""
    from omniuart.core.device_ui import DeviceUIStore

    store = DeviceUIStore()
    return {"definitions": store.list_definitions()}


# ------------------------------------------------------------------ device dashboard (#230, #246, #318)
def _ui_spec(spec: ProtocolSpec, identifier: str) -> Any:
    from omniuart.core.device_ui import find_device_ui, infer_device_ui_from_spec

    return find_device_ui(spec, file_stem=Path(identifier).stem) or infer_device_ui_from_spec(spec)


@router.get("/dashboard/{identifier}", response_class=HTMLResponse)
def get_device_dashboard(identifier: str) -> str:
    """Serve the device dashboard: the saved or inferred Device UI, driven live by the API below."""
    from omniuart.dashboard_generator import generate_device_dashboard_html

    spec = _load_protocol(identifier)
    return generate_device_dashboard_html(spec, _ui_spec(spec, identifier), api_identifier=identifier)


@router.get("/api/device/{identifier}/state")
def get_device_state(identifier: str, limit: int = 50) -> Dict[str, Any]:
    """Connection, live values (with quality), recent exchanges and transfers for the dashboard."""
    spec = _load_protocol(identifier)
    return {"connection": connection.state(), **consoles.get(spec).snapshot(limit=max(1, min(limit, 200)))}


@router.post("/api/device/{identifier}/refresh")
async def refresh_device(identifier: str) -> Dict[str, Any]:
    """Read the device: send every command that is safe to poll (read-only, expects a response, needs no input)."""
    from omniuart.core.background import is_safe_poll_command

    spec = _load_protocol(identifier)
    console = consoles.get(spec)
    temp = SessionRecorder()
    polled: Dict[str, str] = {}
    try:
        async with connection.use(spec, temp) as session:
            for cmd in spec.commands:
                if is_safe_poll_command(cmd):
                    exchange = await session.send(cmd, {})
                    console.record(exchange)
                    polled[cmd.name] = exchange.status.value
    except NotConnectedError as exc:
        raise _not_connected(exc) from exc
    await _publish(temp.events)
    return {"polled": polled, "connection": connection.state(), **console.snapshot()}


@router.post("/api/device/{identifier}/transfer")
async def start_transfer(identifier: str, req: TransferRequest) -> Dict[str, Any]:
    """Start uploading a file through a transfer widget; poll ``GET .../transfer/{job_id}`` for progress.

    404 unknown widget, 409 not connected or a transfer already running, 422 the protocol defines no
    transfer or the file is not acceptable, 403 read-only link, 428 not confirmed.
    """
    import asyncio
    import base64
    import binascii

    from omniuart.core.transfer_session import SessionTransfer, TransferDefinitionError

    spec = _load_protocol(identifier)
    ui = _ui_spec(spec, identifier)
    widget = next(
        (w for p in ui.panels for g in p.groups for w in g.widgets
         if w.field_ref == req.widget_ref and w.widget_type in ("file_transfer", "firmware_update")),
        None,
    )
    if widget is None:
        raise HTTPException(status_code=404, detail=f"No transfer widget '{req.widget_ref}' in this device's UI")
    if ui.transfer_protocol is None:
        raise HTTPException(status_code=422, detail="This device's UI defines no transfer_protocol, so files cannot be sent")
    try:
        transfer = SessionTransfer(spec, ui.transfer_protocol)
    except TransferDefinitionError as exc:
        raise HTTPException(status_code=422, detail=str(exc)) from exc
    try:
        data = base64.b64decode(req.data_base64, validate=True)
    except (binascii.Error, ValueError) as exc:
        raise HTTPException(status_code=422, detail="data_base64 is not valid base64") from exc

    suffix = Path(req.file_name).suffix.lower()
    if widget.supported_file_types and suffix not in [t.lower() for t in widget.supported_file_types]:
        raise HTTPException(status_code=422, detail=f"'{req.file_name}' is not one of {widget.supported_file_types}")
    limit = widget.max_size_bytes or transfer.manager.capabilities.max_file_size
    if not 0 < len(data) <= limit:
        raise HTTPException(status_code=422, detail=f"file is {len(data)} bytes; it must be 1 to {limit} bytes")
    if connection.read_only:
        raise HTTPException(status_code=403, detail="read-only connection: file transfers change the device")
    needs_confirm = widget.destructive or any(cmd.needs_confirmation for cmd in transfer.commands.values())
    if needs_confirm and not req.confirm:
        raise HTTPException(status_code=428, detail="this transfer changes the device: resend with \"confirm\": true")
    if not connection.connected:
        raise HTTPException(status_code=409, detail="No serial connection. Connect a port first (POST /api/serial/connect).")
    console = consoles.get(spec)
    if console.active_transfer() is not None:
        raise HTTPException(status_code=409, detail="a transfer is already running for this device")

    job = console.add_transfer(req.widget_ref, req.file_name, transfer)

    async def run() -> Any:
        temp = SessionRecorder()
        try:
            async with connection.use(spec, temp) as session:
                job.outcome = await transfer.upload(
                    session, req.file_name, data, file_type=widget.transfer_type or "binary"
                )
        except Exception as exc:  # noqa: BLE001 - the link failed; report it on the job
            transfer.manager.abort(f"transfer failed: {exc}")
            from omniuart.core.transfer_session import TransferOutcome

            job.outcome = TransferOutcome(transfer.manager.state, False, transfer.manager.progress, str(exc))
        await _publish(temp.events)
        return job.outcome

    job.task = asyncio.create_task(run())
    return job.to_dict()


@router.post("/api/device/{identifier}/multipart")
async def start_multipart(identifier: str, req: MultipartRequest) -> Dict[str, Any]:
    """Write (Set) or read (Get) an item larger than one frame, or a block transfer; poll ``GET .../transfer/{job_id}`` for progress.

    A finished read returns the value in ``data_base64``. 404 unknown command, 422 not a multipart
    command or bad value, 403 read-only link for a write, 428 not confirmed, 409 not connected or busy.
    """
    import asyncio
    import base64
    import binascii

    from omniuart.core.block_transfer import BlockTransfer
    from omniuart.core.multipart import MultipartOutcome, MultipartTransfer

    spec, cmd = _resolve(identifier, req.command)
    found = spec.multipart_for(cmd)
    blocks = spec.block_transfer_for(cmd)
    if found is not None:
        name, direction = found[0].name, found[1]
    elif blocks is not None:
        name, direction = blocks.name, blocks.direction
    else:
        raise HTTPException(status_code=422, detail=f"'{cmd.name}' does not use a multipart or block transfer definition")
    params = dict(req.params)
    data: Optional[bytes] = None
    if direction == "write":
        if not req.data_base64:
            raise HTTPException(status_code=422, detail="a multipart write needs data_base64")
        try:
            data = base64.b64decode(req.data_base64, validate=True)
        except (binascii.Error, ValueError) as exc:
            raise HTTPException(status_code=422, detail="data_base64 is not valid base64") from exc
        if not data:
            raise HTTPException(status_code=422, detail="the value to write is empty")
        if connection.read_only and not cmd.is_read_only:
            raise HTTPException(status_code=403, detail=f"read-only connection: '{cmd.name}' changes the device")
        if cmd.needs_confirmation and not req.confirm:
            raise HTTPException(status_code=428, detail=f"'{cmd.name}' is {cmd.safety.value}: resend with \"confirm\": true")
    if not connection.connected:
        raise HTTPException(status_code=409, detail="No serial connection. Connect a port first (POST /api/serial/connect).")
    console = consoles.get(spec)
    if console.active_transfer() is not None:
        raise HTTPException(status_code=409, detail="a transfer is already running for this device")

    transfer: Any = MultipartTransfer(spec, cmd) if found is not None else BlockTransfer(spec, cmd)
    job = console.add_transfer(cmd.name, f"{name} ({direction})", transfer, kind=f"multipart_{direction}")

    async def run() -> Any:
        temp = SessionRecorder()
        try:
            async with connection.use(spec, temp) as session:
                if direction == "write":
                    outcome = await transfer.write(session, params, value=data)
                else:
                    outcome = await transfer.read(session, params)
            for exchange in outcome.exchanges:
                console.record(exchange)
            job.outcome = outcome
        except Exception as exc:  # noqa: BLE001 - the link failed or the parameters are invalid; report it on the job
            transfer.manager.abort(f"multipart {direction} failed: {exc}")
            job.outcome = MultipartOutcome(direction, transfer.manager.state, transfer.manager.progress, error=str(exc), status="transport_error")
        await _publish(temp.events)
        return job.outcome

    job.task = asyncio.create_task(run())
    return job.to_dict()


def _job(identifier: str, job_id: str) -> Any:
    job = consoles.get(_load_protocol(identifier)).transfers.get(job_id)
    if job is None:
        raise HTTPException(status_code=404, detail=f"Transfer '{job_id}' not found")
    return job


@router.get("/api/device/{identifier}/transfer/{job_id}")
def get_transfer(identifier: str, job_id: str) -> Dict[str, Any]:
    """Progress of a transfer: state, bytes, chunk, rate, ETA, and whether the device committed it."""
    return dict(_job(identifier, job_id).to_dict())


@router.post("/api/device/{identifier}/transfer/{job_id}/cancel")
def cancel_transfer(identifier: str, job_id: str) -> Dict[str, Any]:
    """Stop a running transfer before its next chunk; the device is sent the abort command if one is defined."""
    job = _job(identifier, job_id)
    job.transfer.cancel()
    return dict(job.to_dict())
