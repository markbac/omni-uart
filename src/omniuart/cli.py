"""OmniUART Command Line Interface (CLI).

Provides protocol help, command dispatching, protocol/script discovery, and test execution.
"""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path
from typing import Any, Dict, List, Optional

from omniuart import __version__
from omniuart.core.catalog import CatalogError, CatalogManager
from omniuart.core.models import ProtocolSpec
from omniuart.services import CatalogService, ErrorKind, ServiceError

if hasattr(sys.stdout, "reconfigure"):
    try:
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")
        sys.stderr.reconfigure(encoding="utf-8", errors="replace")  # type: ignore[union-attr]
    except Exception:
        pass


def _baud_rate(text: str) -> int:
    rate = int(text)
    if rate <= 0:
        raise argparse.ArgumentTypeError(f"{text} is not a positive number")
    return rate


def build_parser() -> argparse.ArgumentParser:
    """Build command line argument parser."""
    parser = argparse.ArgumentParser(
        prog="omniuart",
        description="OmniUART: Universal Schema-Driven UART Protocol Tool",
    )
    parser.add_argument("-v", "--version", action="version", version=f"%(prog)s {__version__}")
    parser.add_argument("--log-file", help="Custom log file path (default: ~/.omniuart/logs/omniuart.log)")
    parser.add_argument("--log-level", default="INFO", choices=["DEBUG", "INFO", "WARNING", "ERROR"], help="Log verbosity level")
    subparsers = parser.add_subparsers(dest="subcommand", help="Available commands")

    # 1. list
    list_parser = subparsers.add_parser("list", help="List all discovered protocol definitions and test scripts")
    list_parser.add_argument("--json", action="store_true", help="Output in JSON format")

    # 2. info (Protocol Help)
    info_parser = subparsers.add_parser("info", help="Display rich protocol help, commands, parameters, and tags")
    info_parser.add_argument("protocol", help="Protocol name, filename, or keyword (e.g. modbus-rtu, ubx)")

    # 3. send (Dispatch Command)
    send_parser = subparsers.add_parser("send", help="Format and send a protocol command")
    send_parser.add_argument("protocol", help="Protocol name or filename")
    send_parser.add_argument("command", help="Command name or ID")
    send_parser.add_argument("--params", "-p", "--param", nargs="*", help="Key=value parameters (e.g. channel=1 speed=50)")
    send_parser.add_argument("--port", "-P", help="Serial port to transmit on (e.g. COM3, /dev/ttyUSB0, or a PySerial URL such as loop://)")
    send_parser.add_argument("--baudrate", "-b", type=_baud_rate, help="Baud rate override (default: from the protocol)")
    send_parser.add_argument("--virtual", action="store_true", help="Transmit to the built-in simulated device instead of a serial port")
    send_parser.add_argument("--timeout", type=int, help="Response timeout in milliseconds (default: from the protocol)")
    send_parser.add_argument("--dry-run", action="store_true", help="Only build and print the frame; transmit nothing")
    send_parser.add_argument("--read-only", action="store_true", help="Refuse any command not marked safety: read_only")
    send_parser.add_argument("--yes", "-y", action="store_true", help="Confirm sending a destructive command")
    send_parser.add_argument("--record", help="Write every transmitted and received frame to this .jsonl file")
    send_parser.add_argument("--output", "-o", help="Multipart read: write the whole item value to this file")

    # 4. run (Run Automation Script)
    run_parser = subparsers.add_parser("run", help="Execute an automated sequence test script")
    run_parser.add_argument("script", help="Script name, filename or path (e.g. ubx-baud-switch-sequence.json)")
    run_parser.add_argument("--port", "-P", help="Serial port to run against (e.g. COM3, /dev/ttyUSB0, or a PySerial URL such as loop://)")
    run_parser.add_argument("--baudrate", "-b", type=_baud_rate, help="Baud rate override (default: from the protocol)")
    run_parser.add_argument("--virtual", action="store_true", help="Run against the built-in simulated device instead of a serial port")
    run_parser.add_argument("--protocol", help="Protocol name or file to use instead of the one named in the script")
    run_parser.add_argument("--read-only", action="store_true", help="Refuse any step whose command is not marked safety: read_only")
    run_parser.add_argument("--record", help="Write every transmitted and received frame to this .jsonl file")
    run_parser.add_argument("--report", help="Write a machine-readable JSON result report to this file")

    # 5. docs (Generate Documentation)
    docs_parser = subparsers.add_parser("docs", help="Auto-generate Markdown/HTML protocol specification documentation site")
    docs_parser.add_argument("protocol", nargs="?", default=None, help="Protocol name or filename (or omitted when using --all)")
    docs_parser.add_argument("--all", action="store_true", help="Build full documentation site for all discovered protocols")
    docs_parser.add_argument("--format", choices=["markdown", "html"], default="html", help="Documentation output format")
    docs_parser.add_argument("--output-dir", "-o", default="_site", help="Output directory path")

    # 6. lint (Protocol Linter)
    lint_parser = subparsers.add_parser("lint", help="Lint and validate protocol definition file against JSON Schema")
    lint_parser.add_argument("file", help="Path to YAML or JSON protocol definition file")

    # 7. convert (Schema Format Converter)
    convert_parser = subparsers.add_parser("convert", help="Convert legacy protocol into standard uart-interface.schema.json format")
    convert_parser.add_argument("file", help="Path to legacy protocol definition file")
    convert_parser.add_argument("--output", "-o", help="Output JSON file path")
    convert_parser.add_argument("--lossy", action="store_true", help="Convert even if the kit format cannot express every setting (the losses are listed on stderr)")

    # 8. fuzz (Protocol Fuzzer & MCU Stress Tester)
    fuzz_parser = subparsers.add_parser("fuzz", help="Run automated fuzzing & MCU firmware stress testing campaign")
    fuzz_parser.add_argument("protocol", help="Protocol name or filename to fuzz")
    fuzz_parser.add_argument("--vectors", "-n", type=int, default=20, help="Number of fuzz test vectors to run")
    fuzz_parser.add_argument("--seed", type=int, default=None, help="Seed for reproducible random mutations (printed in the summary)")
    fuzz_parser.add_argument("--port", "-P", help="Serial port to target (e.g. COM3, /dev/ttyUSB0, loop://)")
    fuzz_parser.add_argument("--baudrate", "-b", type=_baud_rate, help="Baud rate override (default: from the protocol)")
    fuzz_parser.add_argument("--virtual", action="store_true", help="Target virtual simulator instead of physical serial port")
    fuzz_parser.add_argument("--read-only", action="store_true", help="Only fuzz read_only commands")
    fuzz_parser.add_argument("--yes", "-y", action="store_true", help="Confirm sending destructive commands to real hardware")

    # 9. replay (Session Replay Engine)
    replay_parser = subparsers.add_parser("replay", help="Replay recorded session transactions onto a serial transport")
    replay_parser.add_argument("session_file", help="Path to recorded .jsonl session file")
    replay_parser.add_argument("--speed", type=float, default=1.0, help="Playback speed multiplier (0 = max speed, default: 1.0)")
    replay_parser.add_argument("--port", "-P", help="Serial port to target (e.g. COM3, /dev/ttyUSB0, loop://)")
    replay_parser.add_argument("--protocol", help="Protocol name or file whose serial settings (baud rate, byte size, parity, stop bits, flow control) to use on the port")
    replay_parser.add_argument("--baudrate", "-b", type=_baud_rate, help="Baud rate override (default: from --protocol, else 115200)")
    replay_parser.add_argument("--virtual", action="store_true", help="Target VirtualTransport instead of physical serial port")

    # 10. ui (Interactive Dynamic UI Launcher)
    ui_parser = subparsers.add_parser("ui", help="Launch interactive UI application")
    ui_parser.add_argument("protocol", nargs="?", help="Protocol name or file to open")
    ui_parser.add_argument("--host", default="127.0.0.1", help="UI server bind host (default: 127.0.0.1)")
    ui_parser.add_argument("--port", type=int, default=8000, help="UI server bind port (default: 8000)")
    ui_parser.add_argument("--mode", choices=["desktop", "web"], default="desktop", help="UI display mode: 'desktop' (native window) or 'web' (browser tab)")
    ui_parser.add_argument("--no-browser", action="store_true", help="Do not automatically open browser in web mode")
    ui_parser.add_argument("--designer", action="store_true", help="Launch visual Device UI Designer editor (#241)")

    # designer (Visual Device UI Designer)
    designer_parser = subparsers.add_parser("designer", help="Launch visual Device UI Designer editor (#241)")
    designer_parser.add_argument("protocol", nargs="?", help="Protocol definition file or catalog name")
    designer_parser.add_argument("--host", default="127.0.0.1", help="UI server bind host (default: 127.0.0.1)")
    designer_parser.add_argument("--port", type=int, default=8000, help="UI server bind port (default: 8000)")
    designer_parser.add_argument("--mode", choices=["desktop", "web"], default="web", help="Display mode: 'desktop' or 'web'")
    designer_parser.add_argument("--no-browser", action="store_true", help="Do not automatically open browser")

    # dashboard (Live Device Console)
    dashboard_parser = subparsers.add_parser("dashboard", help="Open the live device console for a protocol")
    dashboard_parser.add_argument("protocol", help="Protocol definition file or catalog name")
    dashboard_parser.add_argument("--host", default="127.0.0.1", help="UI server bind host (default: 127.0.0.1)")
    dashboard_parser.add_argument("--port", type=int, default=8000, help="UI server bind port (default: 8000)")
    dashboard_parser.add_argument("--mode", choices=["desktop", "web"], default="web", help="Display mode: 'desktop' or 'web'")
    dashboard_parser.add_argument("--no-browser", action="store_true", help="Do not automatically open browser")

    # 11. generate (Artefact Generator)
    gen_parser = subparsers.add_parser("generate", help="Generate Wireshark dissector, C header, Python dataclasses, or JSON Schema")
    gen_parser.add_argument("target", choices=["wireshark", "c", "python", "schema", "asyncapi"], help="Generation target: wireshark, c, python, schema, or asyncapi")
    gen_parser.add_argument("protocol", nargs="?", help="Protocol name or file (required except for schema target)")
    gen_parser.add_argument("--output", "-o", help="Target output file path")

    # 12. ports (List Host Serial Ports & Active Virtual Pairs)
    ports_parser = subparsers.add_parser("ports", help="List detected physical serial ports and active virtual ports")
    ports_parser.add_argument("--json", action="store_true", help="Output in JSON format")

    # 13. monitor (Live Packet Monitoring)
    monitor_parser = subparsers.add_parser("monitor", help="Live monitor and decode UART packet stream")
    monitor_parser.add_argument("protocol", help="Protocol definition file or catalog name")
    monitor_parser.add_argument("--port", "-P", help="Serial port to monitor")
    monitor_parser.add_argument("--baudrate", "-b", type=_baud_rate, help="Baud rate (default: from protocol)")
    monitor_parser.add_argument("--virtual", action="store_true", help="Monitor virtual transport")
    monitor_parser.add_argument("--duration", type=float, default=None, help="Monitoring duration in seconds (default: indefinite)")
    monitor_parser.add_argument("--jsonl", help="Path to write captured packets as JSON Lines")

    # 14. dissect (Frame Dissector & Diagnostic Inspector)
    dissect_parser = subparsers.add_parser("dissect", help="Dissect raw UART frame bytes and show diagnostic breakdown")
    dissect_parser.add_argument("protocol", help="Protocol definition file or catalog name")
    dissect_parser.add_argument("frame_hex", help="Hex string of raw frame bytes")
    dissect_parser.add_argument("--direction", choices=["request", "response", "any"], default="request", help="Frame direction")

    # 15. visualize (Protocol Topology & Frame Visualizer)
    visualize_parser = subparsers.add_parser("visualize", help="Visualize protocol frame structures and command topologies")
    visualize_parser.add_argument("protocol", help="Protocol definition file or catalog name")
    visualize_parser.add_argument("--format", choices=["mermaid", "svg", "html"], default="mermaid", help="Visualization format")
    visualize_parser.add_argument("--output", "-o", help="Output file path")

    # 16. hil (Hardware-In-The-Loop Runner)
    hil_parser = subparsers.add_parser("hil", help="Run Hardware-In-The-Loop test suite against target")
    hil_parser.add_argument("script", help="Test script file or catalog name")
    hil_parser.add_argument("--port", "-P", help="Serial port to target")
    hil_parser.add_argument("--baudrate", "-b", type=_baud_rate, help="Baud rate override")
    hil_parser.add_argument("--virtual", action="store_true", help="Use virtual simulator target")
    hil_parser.add_argument("--pulse-reset", action="store_true", help="Opt-in power/reset pulse")
    hil_parser.add_argument("--artifacts", help="Directory to export PCAPNG and session logs")
    hil_parser.add_argument("--read-only", action="store_true", help="Run in read-only mode")

    # 17. benchmark (Performance Benchmark)
    benchmark_parser = subparsers.add_parser("benchmark", help="Run protocol encoding/decoding performance benchmarks")
    benchmark_parser.add_argument("protocol", help="Protocol definition file or catalog name")
    benchmark_parser.add_argument("--iterations", "-n", type=int, default=5000, help="Number of benchmark iterations")

    # 18. export (Export Protocol)
    export_parser = subparsers.add_parser("export", help="Export protocol to CSV, JSON Schema, or Wireshark format")
    export_parser.add_argument("protocol", help="Protocol definition file or catalog name")
    export_parser.add_argument("--format", choices=["csv", "json", "c", "wireshark", "python"], default="csv", help="Export format")
    export_parser.add_argument("--output", "-o", help="Output file path")

    # 19. import (Import Protocol)
    import_parser = subparsers.add_parser("import", help="Import a protocol from CSV or from an AsyncAPI document with x-omniuart extensions")
    import_parser.add_argument("source", help="'asyncapi' or 'csv' followed by the file, or just the file (CSV)")
    import_parser.add_argument("file", nargs="?", help="Path to the input file when a format is given")
    import_parser.add_argument("--output", "-o", help="Output file path (.yaml or .json)")

    return parser



def format_protocol_help(spec: ProtocolSpec) -> str:
    """Generate rich protocol help documentation for terminal output."""
    lines: List[str] = []
    meta = spec.metadata
    lines.append("=" * 70)
    lines.append(f" PROTOCOL HELP: {meta.name} (v{meta.version})")
    lines.append("=" * 70)
    if meta.description:
        lines.append(f" Description : {meta.description}")
    lines.append(f" Baudrate    : {spec.serial_config.baudrate} bps")
    lines.append(f" Framing     : {spec.serial_config.summary} ({spec.framing.type.value})")
    if spec.framing.integrity:
        lines.append(f" Integrity   : {spec.framing.integrity.algorithm}")
    lines.append("-" * 70)

    # Group commands by tag
    tagged_map: Dict[str, List[Any]] = {}
    for cmd in spec.commands:
        tags = cmd.tags if cmd.tags else ["general"]
        for tag in tags:
            tagged_map.setdefault(tag, []).append(cmd)

    lines.append(" COMMAND CATALOG & PARAMETERS:")
    lines.append("-" * 70)

    for tag, cmds in tagged_map.items():
        lines.append(f"\n  🏷️  [{tag.upper()} TAB]")
        for cmd in cmds:
            desc = f" - {cmd.description}" if cmd.description else ""
            lines.append(f"    • {cmd.name} (ID: {cmd.id}){desc}")
            safety_reason_str = f" [{cmd.safety_reason}]" if cmd.safety_reason else ""
            lines.append(f"      Safety: {cmd.safety.value}{safety_reason_str}")
            if cmd.parameters:
                lines.append("      Parameters:")
                for p in cmd.parameters:
                    unit_str = f" [{p.unit}]" if p.unit else ""
                    range_str = f" (min: {p.min}, max: {p.max})" if p.min is not None else ""
                    options_str = f" options: {p.options}" if p.options else ""
                    lines.append(f"        - {p.name}: {p.type.value}{unit_str}{range_str}{options_str}")
            if cmd.response:
                lines.append(f"      Expected Response (timeout: {cmd.response.timeout_ms}ms):")
                for rf in cmd.response.fields:
                    rf_unit = f" [{rf.unit}]" if rf.unit else ""
                    lines.append(f"        <- {rf.name}: {rf.type.value}{rf_unit}")

    if not spec.commands:
        lines.append("  (no host-to-device commands defined)")

    if spec.telemetry:
        lines.append("\n DEVICE-INITIATED MESSAGES:")
        lines.append("-" * 70)
        for msg in spec.telemetry:
            desc = f" - {msg.description}" if msg.description else ""
            lines.append(f"    • {msg.name} (ID: {msg.id}){desc}")
            for f in msg.fields:
                f_unit = f" [{f.unit}]" if f.unit else ""
                lines.append(f"        <- {f.name}: {f.type.value}{f_unit}")

    lines.append("\n" + "=" * 70)
    return "\n".join(lines)


# Exit codes for a ServiceError, by kind: not found 1, bad input or refused 2, link failure 3.
_EXIT_CODES = {
    ErrorKind.NOT_FOUND: 1,
    ErrorKind.INVALID: 2,
    ErrorKind.BLOCKED: 2,
    ErrorKind.CONFIRMATION_REQUIRED: 2,
    ErrorKind.TRANSPORT: 3,
}


def _send_command(spec: ProtocolSpec, command: str, params: Dict[str, Any], args: argparse.Namespace) -> int:
    """Encode, transmit and report one command. Exit codes: 0 ok, 1 no valid response, 2 bad input, 3 transport error."""
    from omniuart.core.session import ExchangeStatus
    from omniuart.services import CommandExecutionService, TransportSelectionError

    cmd = CatalogService().get_command(spec, command)
    print(f"Command '{cmd.name}' (ID: {cmd.id}) on protocol '{spec.metadata.name}'")
    try:
        sent = CommandExecutionService().execute(
            spec, command, params,
            port=args.port, baudrate=args.baudrate, virtual=args.virtual, timeout_ms=args.timeout,
            dry_run=args.dry_run, read_only=args.read_only, confirmed=args.yes, record_file=args.record,
        )
    except ServiceError as exc:
        if exc.kind is ErrorKind.CONFIRMATION_REQUIRED:
            print(f"Error: '{cmd.name}' is marked destructive. Repeat with --yes to send it.", file=sys.stderr)
        elif isinstance(exc, TransportSelectionError):
            print(f"Error: {exc}. Use --port <port>, --virtual, or --dry-run.", file=sys.stderr)
        else:
            print(f"Error: {exc}", file=sys.stderr)
        return _EXIT_CODES[exc.kind]
    found = spec.multipart_for(cmd)
    if found is not None and spec.multipart and _is_multipart_send(spec, cmd, params):
        what = f"{sent.packets} packet(s)" if sent.packets else "packet count from the first reply"
        print(f"  Multipart : {found[0].name} ({found[1]}, {what})")
        print(f"  Request   : {sent.request.hex(' ').upper()} ({len(sent.request)} bytes, first packet)")
    else:
        print(f"  Request   : {sent.request.hex(' ').upper()} ({len(sent.request)} bytes)")

    exchange = sent.exchange
    if exchange is None:
        print("  Status    : DRY-RUN (nothing transmitted)")
        return 0
    if exchange.status is ExchangeStatus.TRANSPORT_ERROR:
        print(f"  Status    : TRANSPORT ERROR - {exchange.error}", file=sys.stderr)
        return 3
    if exchange.multipart is not None:
        print(f"  Response  : {len(exchange.response_bytes)} bytes in {len(exchange.frames)} frame(s), {exchange.latency_ms:.1f} ms")
    elif exchange.response_bytes:
        print(f"  Response  : {exchange.response_bytes.hex(' ').upper()} ({len(exchange.response_bytes)} bytes, {exchange.latency_ms:.1f} ms)")
    if not exchange.ok:
        print(f"  Status    : FAILED - {exchange.error}", file=sys.stderr)
        return 1
    if exchange.response is None:
        print("  Status    : SENT (command defines no response)")
        return 0
    data = exchange.multipart.get("data") if exchange.multipart else None
    if getattr(args, "output", None):
        if data is None:
            print("Error: --output needs a multipart read command; nothing was written.", file=sys.stderr)
            return 2
        Path(args.output).write_bytes(data)
        print(f"  Saved     : {len(data)} bytes to {args.output}")
    for name, value in exchange.fields.items():
        text = str(value)
        print(f"    {name} = {text if len(text) <= 96 else text[:93] + '...'}")
    print("  Status    : OK")
    return 0


def _is_multipart_send(spec: ProtocolSpec, cmd: Any, params: Dict[str, Any]) -> bool:
    from omniuart.core.multipart import multipart_request

    return multipart_request(spec, cmd, params) is not None


def _load_multipart_value(spec: ProtocolSpec, command: str, params: Dict[str, Any]) -> Optional[int]:
    """Replace a multipart value written ``@file`` with the file's bytes; returns an exit code on error."""
    cmd = spec.get_command(command) or spec.get_command_by_id(command)
    found = spec.multipart_for(cmd) if cmd is not None else None
    if found is None:
        return None
    value = params.get(found[0].value_param)
    if isinstance(value, str) and value.startswith("@"):
        path = Path(value[1:])
        try:
            params[found[0].value_param] = path.read_bytes()
        except OSError as exc:
            print(f"Error: cannot read '{path}': {exc}", file=sys.stderr)
            return 2
    return None


def _native_document(spec: ProtocolSpec) -> Dict[str, Any]:
    """``spec`` as a native protocol document; enum option values keep their type (JSON mode makes keys text)."""
    data = spec.model_dump(mode="json", exclude_defaults=True)
    raw = spec.model_dump(exclude_defaults=True)

    def repair(out: Any, src: Any) -> None:
        if isinstance(out, dict) and isinstance(src, dict):
            for key, value in out.items():
                if key == "options" and isinstance(src.get(key), dict):
                    out[key] = dict(src[key])
                else:
                    repair(value, src.get(key))
        elif isinstance(out, list) and isinstance(src, list):
            for a, b in zip(out, src, strict=False):
                repair(a, b)

    repair(data, raw)
    data.setdefault("framing", {})["type"] = spec.framing.type.value
    return data


def _import_asyncapi(path: Path, text: str, output: Optional[str]) -> int:
    """Import an AsyncAPI document; every error and anything not mapped exactly is listed (#346)."""
    import yaml

    from omniuart.core.asyncapi_importer import AsyncAPIImportError, import_asyncapi

    try:
        doc = yaml.safe_load(text) if path.suffix.lower() in (".yaml", ".yml") else json.loads(text)
    except (yaml.YAMLError, json.JSONDecodeError) as exc:
        print(f"Error: cannot parse '{path}': {exc}", file=sys.stderr)
        return 2
    try:
        spec, report = import_asyncapi(doc, source_name=path.name)
    except AsyncAPIImportError as exc:
        print(f"Error: {exc}", file=sys.stderr)
        for warning in exc.report.warnings:
            print(f"  warning: {warning}", file=sys.stderr)
        return 2
    print(f"Imported protocol '{spec.metadata.name}' ({len(spec.commands)} commands, {len(spec.telemetry)} telemetry messages)")
    for warning in report.warnings:
        print(f"  warning: {warning}")
    data = _native_document(spec)
    if output:
        out = Path(output)
        rendered = yaml.safe_dump(data, sort_keys=False, allow_unicode=True) if out.suffix.lower() in (".yaml", ".yml") else json.dumps(data, indent=2)
        out.write_text(rendered, encoding="utf-8")
        print(f"Saved imported protocol to {output}")
    else:
        print(yaml.safe_dump(data, sort_keys=False, allow_unicode=True))
    return 0


def _run_script(args: argparse.Namespace) -> int:
    """Execute a script against a real or simulated device. Exit codes follow ScriptResult.exit_code."""
    from omniuart.core.runner import EXIT_FAILED, EXIT_INVALID, EXIT_TRANSPORT, StepStatus
    from omniuart.services import AutomationService, TransportSelectionError

    symbols = {StepStatus.PASSED: "PASS", StepStatus.FAILED: "FAIL", StepStatus.ERROR: "ERROR", StepStatus.SKIPPED: "SKIP"}

    def start(script: Any, spec: ProtocolSpec) -> None:
        print(f"Running script '{script.meta.name}' ({len(script.steps)} steps) on protocol '{spec.metadata.name}'...")

    def show(step: Any) -> None:
        print(f"  [{symbols[step.status]}] {step.index}. {step.name} ({step.duration_ms:.0f} ms)")
        if step.message and step.status is not StepStatus.PASSED:
            print(f"         {step.message}")

    try:
        outcome = AutomationService().run(
            args.script, protocol=args.protocol, port=args.port, baudrate=args.baudrate, virtual=args.virtual,
            read_only=args.read_only, record_file=args.record, report_file=args.report,
            on_start=start, on_step=show, on_log=lambda m: print(f"         log: {m}"),
        )
    except TransportSelectionError as exc:
        print(f"Error: {exc}. Use --port <port> or --virtual.", file=sys.stderr)
        return EXIT_INVALID
    except ServiceError as exc:
        hint = " Use --protocol." if "for this script" in str(exc) else ""
        print(f"Error: {exc}.{hint}", file=sys.stderr)
        return {ErrorKind.NOT_FOUND: 1, ErrorKind.TRANSPORT: EXIT_TRANSPORT}.get(exc.kind, EXIT_INVALID)

    result = outcome.result
    counts = {status: sum(1 for s in result.steps if s.status is status) for status in StepStatus}
    print(f"Result: {'PASSED' if result.passed else 'FAILED'} - {counts[StepStatus.PASSED]} passed, {counts[StepStatus.FAILED]} failed, "
          f"{counts[StepStatus.ERROR]} errors, {counts[StepStatus.SKIPPED]} skipped")
    return result.exit_code if result.steps else EXIT_FAILED


def main(argv: Optional[List[str]] = None) -> int:
    """Main CLI entrypoint."""
    from omniuart.core.logger import setup_logging

    parser = build_parser()
    args = parser.parse_args(argv)

    setup_logging(log_file=getattr(args, "log_file", None), log_level=getattr(args, "log_level", "INFO"))

    catalog = CatalogManager()
    try:
        return _run(args, catalog)
    except ServiceError as exc:
        print(f"Error: {exc}", file=sys.stderr)
        return _EXIT_CODES[exc.kind]
    except CatalogError as exc:
        print(f"Error: {exc}", file=sys.stderr)
        return 1


def _run(args: argparse.Namespace, catalog: CatalogManager) -> int:
    """Run the parsed subcommand."""
    service = CatalogService(catalog)
    if args.subcommand == "list":
        summary = service.summary()
        if getattr(args, "json", False):
            print(json.dumps(summary, indent=2))
        else:
            print(f"\nDiscovered Protocols ({summary['protocols_found']}):")
            for p in summary["protocols"]:
                print(f"  - {p['filename']} : {p['name']} (v{p['version']}, {p['commands_count']} cmds)")
            if summary.get("errors"):
                print(f"\nFailed to Load ({len(summary['errors'])}):")
                for err in summary["errors"]:
                    print(f"  - {err['filename']}: {err['error']}")
            print(f"\nDiscovered Scripts ({summary['scripts_found']}):")
            for s in summary["scripts"]:
                print(f"  - {s['filename']} : {s['name']} (Target: {s['protocol']})")
        return 0

    elif args.subcommand == "info":
        try:
            spec = service.get_protocol(args.protocol)
        except ServiceError as exc:
            print(f"Error loading protocol '{args.protocol}': {exc}", file=sys.stderr)
            return 1
        print(format_protocol_help(spec))
        return 0

    elif args.subcommand == "send":
        spec = service.get_protocol(args.protocol)
        params_dict = {}
        for item in args.params or []:
            if "=" not in item:
                print(f"Error: parameter '{item}' must be written key=value.", file=sys.stderr)
                return 2
            key, value = item.split("=", 1)
            params_dict[key.strip()] = value.strip()
        loaded = _load_multipart_value(spec, args.command, params_dict)
        if loaded is not None:
            return loaded
        return _send_command(spec, args.command, params_dict, args)

    elif args.subcommand == "run":
        return _run_script(args)

    elif args.subcommand == "docs":
        from omniuart.services import DocumentationService
        docs = DocumentationService(service).generate(
            protocol=args.protocol, all_protocols=args.all, fmt=args.format, output_dir=args.output_dir
        )
        for failure in docs.failures:
            print(f"Error: {failure}", file=sys.stderr)
        if docs.site:
            print(f"Built complete protocol documentation site at: {docs.site.resolve()}")
        elif args.all or not args.protocol:
            print(f"Generated Markdown protocol docs for {len(docs.written)} protocols: {Path(args.output_dir).resolve()}")
        else:
            print(f"Generated protocol docs: {docs.written[0].resolve()}")
        return 1 if docs.failures else 0

    elif args.subcommand == "lint":
        from omniuart.linter import lint_protocol_file
        is_valid, errors = lint_protocol_file(args.file)
        if is_valid:
            print(f"✅ [VALID] Protocol file '{args.file}' passed all linting & schema validations.")
            return 0
        else:
            print(f"❌ [LINT ERRORS] Protocol file '{args.file}' failed validation:", file=sys.stderr)
            for err in errors:
                print(f"   • {err}", file=sys.stderr)
            return 1

    elif args.subcommand == "convert":
        from omniuart.linter import ConversionLossError, convert_protocol_to_kit
        try:
            kit_data = convert_protocol_to_kit(args.file, output_path=args.output, lossy=args.lossy)
        except ConversionLossError as exc:
            print(f"Error: converting '{args.file}' would lose {len(exc.losses)} value(s) the kit format cannot express:", file=sys.stderr)
            for loss in exc.losses[:40]:
                print(f"  - {loss}", file=sys.stderr)
            if len(exc.losses) > 40:
                print(f"  ... and {len(exc.losses) - 40} more", file=sys.stderr)
            print("Nothing was written. Re-run with --lossy to convert anyway.", file=sys.stderr)
            return 1
        if args.lossy:
            from omniuart.linter import find_conversion_losses
            from omniuart.core.models import load_protocol
            lost = find_conversion_losses(load_protocol(args.file), kit_data)
            if lost:
                print(f"Warning: {len(lost)} value(s) were not preserved (first: {lost[0]})", file=sys.stderr)
        if args.output:
            print(f"Successfully converted '{args.file}' to kit schema format: {args.output}")
        else:
            print(json.dumps(kit_data, indent=2))
        return 0

    elif args.subcommand == "fuzz":
        from omniuart.services import FuzzingService
        try:
            name = service.get_protocol(args.protocol).metadata.name
        except ServiceError as exc:
            print(f"Error: {exc}", file=sys.stderr)
            return 2  # bad input; 1 means the campaign found problems
        target = "virtual simulator" if args.virtual or not args.port else args.port
        print(f"Starting Fuzzing Campaign for '{name}' on {target} ({args.vectors} vectors)...")
        fuzz = FuzzingService(service).run(
            args.protocol, vectors=args.vectors, seed=args.seed, port=args.port, baudrate=args.baudrate,
            virtual=args.virtual, read_only=args.read_only, confirmed=args.yes,
        )
        report = fuzz.report
        print("Campaign Completed:")
        print(f"  Target                 : {fuzz.target}")
        print(f"  Seed                   : {report.seed if report.seed is not None else 'random'}")
        print(f"  Total Vectors Executed : {report.total_vectors}")
        print(f"  Handled correctly      : {report.handled_count}")
        print(f"  Refused valid requests : {report.refused_count} (counted as handled)")
        print(f"  Unexpectedly accepted  : {report.unexpected_count}")
        print(f"  Malformed responses    : {report.malformed_count}")
        print(f"  Hangs / Timeouts       : {report.hang_count}")
        print(f"  Transport errors       : {report.crash_count}")
        return 0 if report.passed else 1

    elif args.subcommand == "replay":
        from omniuart.services import ReplayService
        speed_str = "max" if args.speed == 0 else f"{args.speed}x"
        print(f"Replaying session file: {args.session_file} (speed: {speed_str})...")
        replayed = ReplayService(service).replay(
            args.session_file, port=args.port, baudrate=args.baudrate, virtual=args.virtual, speed=args.speed, protocol=args.protocol
        )
        print(f"Replayed {replayed.frames_sent} frame(s), skipped {replayed.frames_skipped}.")
        if replayed.truncated:
            print("Replay stopped early: the maximum replay duration was reached.", file=sys.stderr)
            return 1
        return 0

    elif args.subcommand == "generate":
        from omniuart.services import GeneratorService
        out_str = GeneratorService(service).generate(args.target, args.protocol)
        if args.output:
            Path(args.output).write_text(out_str, encoding="utf-8")
            print(f"Generated {args.target} artefact at {args.output}")
        else:
            print(out_str)
        return 0

    elif args.subcommand == "ports":
        from omniuart.core.transport import list_available_ports
        ports = list_available_ports()
        if getattr(args, "json", False):
            print(json.dumps(ports, indent=2))
        else:
            if not ports:
                print("No serial ports detected.")
            else:
                print(f"{'PORT':<16} {'DESCRIPTION':<32} HARDWARE ID")
                print("-" * 68)
                for p in ports:
                    print(f"{p['device']:<16} {p['description']:<32} {p['hwid']}")
        return 0

    elif args.subcommand == "monitor":
        import asyncio
        from omniuart.core.codec import FrameCodec
        from omniuart.core.recorder import SessionRecorder
        from omniuart.core.session import create_transport
        spec = service.get_protocol(args.protocol)

        try:
            transport = create_transport(spec, port=args.port, baudrate=args.baudrate, virtual=args.virtual)
        except Exception as exc:
            print(f"Error initializing transport: {exc}", file=sys.stderr)
            return 3

        print(f"Monitoring '{spec.metadata.name}' on {args.port or 'virtual transport'}...")
        recorder = SessionRecorder(protocol_name=spec.metadata.name) if getattr(args, "jsonl", None) else None

        async def _monitor() -> None:
            assert spec is not None
            codec = FrameCodec(spec)
            if not transport.is_open:
                await transport.open()
            loop = asyncio.get_running_loop()
            start_ts = loop.time()
            buf = b""
            try:
                while True:
                    if args.duration and (loop.time() - start_ts) >= args.duration:
                        break
                    chunk = await transport.read(size=256, timeout_ms=100)
                    if not chunk:
                        continue
                    buf += chunk
                    frames, buf = codec.extract_frames(buf, direction="any")
                    for fr in frames:
                        status = "VALID" if fr.ok else f"INVALID ({fr.error})"
                        print(f"[{loop.time() - start_ts:.3f}s] Frame '{fr.name or 'unknown'}' ({len(fr.raw)} B) Status: {status}")
                        if fr.fields:
                            for fn, fv in fr.fields.items():
                                print(f"    {fn} = {fv}")
                        if recorder:
                            recorder.record("rx", fr.raw, command_name=fr.name, command_id=fr.message_id, decoded_fields=fr.fields)
            except asyncio.CancelledError:
                pass
            finally:
                if transport.is_open:
                    await transport.close()
                if recorder and getattr(args, "jsonl", None):
                    recorder.export_jsonl(args.jsonl)

        try:
            asyncio.run(_monitor())
            return 0
        except KeyboardInterrupt:
            print("\nMonitoring stopped by user.")
            if recorder and getattr(args, "jsonl", None):
                recorder.export_jsonl(args.jsonl)
            return 0

    elif args.subcommand == "dissect":
        from omniuart.core.dissector import dissect_frame
        spec = service.get_protocol(args.protocol)
        clean_hex = args.frame_hex.replace(" ", "").replace("0x", "")
        try:
            frame_bytes = bytes.fromhex(clean_hex)
        except ValueError:
            print(f"Error: Invalid hex string '{args.frame_hex}'", file=sys.stderr)
            return 2
        dissected = dissect_frame(spec, frame_bytes, direction=args.direction)
        print(dissected.format_diagnostic_text())
        return 0 if dissected.valid else 1

    elif args.subcommand == "visualize":
        from omniuart.visualizer import visualize_protocol
        spec = service.get_protocol(args.protocol)
        chart_str = visualize_protocol(spec, format=args.format)
        if args.output:
            Path(args.output).write_text(chart_str, encoding="utf-8")
            print(f"Saved visualization to {args.output}")
        else:
            print(chart_str)
        return 0

    elif args.subcommand == "hil":
        import asyncio
        from omniuart.hil import HILConfig, HILOrchestrator
        config = HILConfig(
            port=args.port,
            baudrate=args.baudrate,
            virtual=args.virtual,
            pulse_reset=args.pulse_reset,
            artifacts_dir=args.artifacts,
        )
        orchestrator = HILOrchestrator(config, catalog=catalog)
        try:
            result = asyncio.run(orchestrator.run_hil_test(args.script, read_only=args.read_only))
            print(f"HIL Test Campaign: {'PASSED' if result.success else 'FAILED'}")
            print(f"  Total Steps : {result.total_steps}")
            print(f"  Passed      : {result.passed_steps}")
            print(f"  Failed      : {result.failed_steps}")
            print(f"  Skipped     : {result.skipped_steps}")
            print(f"  Duration    : {result.duration_ms:.1f} ms")
            if result.error_summary:
                print(f"  Error       : {result.error_summary}")
            if result.artifacts:
                print("  Artifacts   :")
                for art in result.artifacts:
                    print(f"    - {art}")
            return result.exit_code
        except Exception as exc:
            print(f"HIL execution error: {exc}", file=sys.stderr)
            return 2

    elif args.subcommand == "benchmark":
        from omniuart.benchmarks import PerformanceBenchmarkSuite
        proto_name = getattr(args, "protocol", None) or "sample"
        suite = PerformanceBenchmarkSuite()
        bench_res = suite.run_suite()
        print(f"Benchmark Performance Suite Results ({proto_name}):")
        for b_name, b_metrics in bench_res.get("benchmarks", {}).items():
            print(f"  - {b_name:<20} : {b_metrics.get('ops_per_sec', 0):,.0f} ops/sec ({b_metrics.get('avg_latency_us', 0):.2f} us/op)")
        return 0

    elif args.subcommand == "export":
        from omniuart.importers_exporters import export_csv_protocol
        spec = service.get_protocol(args.protocol)
        fmt = args.format.lower()
        if fmt == "csv":
            out_str = export_csv_protocol(spec)
        elif fmt == "json":
            out_str = json.dumps(spec.model_dump(mode="json"), indent=2)
        elif fmt == "c":
            from omniuart.generators import generate_c_header
            out_str = generate_c_header(spec)
        elif fmt == "python":
            from omniuart.generators import generate_python_dataclasses
            out_str = generate_python_dataclasses(spec)
        elif fmt == "wireshark":
            from omniuart.generators import generate_wireshark_dissector
            out_str = generate_wireshark_dissector(spec)
        else:
            print(f"Export format '{fmt}' not supported.", file=sys.stderr)
            return 1
        if args.output:
            Path(args.output).write_text(out_str, encoding="utf-8")
            print(f"Exported protocol to {args.output}")
        else:
            print(out_str)
        return 0

    elif args.subcommand == "import":
        from omniuart.importers_exporters import import_csv_protocol
        if args.file is None:
            fmt, path = "csv", args.source
        elif args.source in ("csv", "asyncapi"):
            fmt, path = args.source, args.file
        else:
            print(f"Error: unknown import format '{args.source}' (use asyncapi or csv).", file=sys.stderr)
            return 2
        in_file = Path(path)
        if not in_file.exists():
            print(f"Error: File '{path}' not found.", file=sys.stderr)
            return 1
        text = in_file.read_text(encoding="utf-8")
        if fmt == "asyncapi":
            return _import_asyncapi(in_file, text, args.output)
        spec, losses = import_csv_protocol(text)
        print(f"Imported protocol '{spec.metadata.name}' ({len(spec.commands)} commands)")
        if losses:
            print("Losses / Defaults during import:")
            for loss_line in losses:
                print(f"  • {loss_line}")
        if args.output:
            out_p = Path(args.output)
            out_p.write_text(json.dumps(spec.model_dump(mode="json"), indent=2), encoding="utf-8")
            print(f"Saved imported protocol to {args.output}")
        return 0

    elif args.subcommand == "ui":
        if getattr(args, "designer", False):
            proto = getattr(args, "protocol", None)
            path = f"/designer/{proto}" if proto else "/designer"
            return launch_ui_server(host=args.host, port=args.port, open_browser=not args.no_browser, mode=args.mode, initial_path=path)
        if getattr(args, "protocol", None):
            from urllib.parse import quote
            service.get_protocol(args.protocol)  # fail here, not in the browser, for an unknown protocol
            return launch_ui_server(host=args.host, port=args.port, open_browser=not args.no_browser, mode=args.mode,
                                    initial_path=f"/?protocol={quote(args.protocol)}")
        return launch_ui_server(host=args.host, port=args.port, open_browser=not args.no_browser, mode=args.mode)

    elif args.subcommand == "dashboard":
        service.get_protocol(args.protocol)  # fail here, not in the browser, for an unknown protocol
        from urllib.parse import quote
        return launch_ui_server(host=args.host, port=args.port, open_browser=not args.no_browser, mode=args.mode,
                                initial_path=f"/dashboard/{quote(args.protocol)}")

    elif args.subcommand == "designer":
        proto = getattr(args, "protocol", None)
        path = f"/designer/{proto}" if proto else "/designer"
        return launch_ui_server(host=args.host, port=args.port, open_browser=not args.no_browser, mode=args.mode, initial_path=path)

    else:
        # Default behavior when launched with no subcommand (e.g. double-clicking standalone EXE)
        print("No subcommand specified. Launching OmniUART Desktop App Window...")
        return launch_ui_server(host="127.0.0.1", port=8000, open_browser=True, mode="desktop")


def launch_ui_server(host: str = "127.0.0.1", port: int = 8000, open_browser: bool = True, mode: str = "desktop", initial_path: str = "") -> int:
    """Launch local Uvicorn FastAPI server and open Desktop App window or browser tab."""
    import threading
    import uvicorn

    if mode == "desktop":
        from omniuart.core.runner import EXIT_INVALID
        from omniuart.ui.desktop import TKINTER_MISSING_MESSAGE, launch_desktop_window, tkinter_available

        if not tkinter_available():
            print(f"Error: {TKINTER_MISSING_MESSAGE}", file=sys.stderr)
            return EXIT_INVALID

    # The UI drives real hardware and has no login, so it only ever listens on a loopback address.
    from omniuart.ui.security import is_loopback_host

    if not is_loopback_host(host):
        print(f"Warning: refusing to listen on '{host}': the web UI is local-only. Using 127.0.0.1 instead.", file=sys.stderr)
        host = "127.0.0.1"

    url = f"http://{host}:{port}{initial_path}"
    print("\n========================================================")
    print(f"  ⚡ OmniUART Interactive Control Workbench ({mode.upper()} Mode)")
    print(f"  URL: {url}")
    print("========================================================\n")

    if mode == "desktop":
        threading.Timer(1.2, lambda: launch_desktop_window(url)).start()
    elif open_browser:
        import webbrowser
        threading.Timer(1.2, lambda: webbrowser.open(url)).start()

    from omniuart.ui.app import app
    uvicorn.run(app, host=host, port=port, log_level="info")
    return 0





if __name__ == "__main__":
    sys.exit(main())
