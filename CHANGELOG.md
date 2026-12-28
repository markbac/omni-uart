# Changelog

All notable changes to the OmniUART project will be documented in this file.

The format is based on [Keep a Changelog 1.1.0](https://keepachangelog.com/en/1.1.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [Unreleased]

### Added
- Web UI: a *Device* page replaces the raw command cards and the dashboard output. Commands that read and write the same thing share one row with a plain name, a data box and *Read* and *Write* buttons, grouped by tag, with search and *Read all*. Large items, firmware images and logs show progress for uploads and downloads, with cancel. Commands that change the device ask "Are you sure?" first and give the `safety_reason`. A bar on every page shows the device's identity and its clock in UTC and local time. A *Display* page shows the device's own screen and buttons, with short and long presses. Reserved `ui:` tags select these commands.
- `IoTMultiSensor` example protocol (`iot_multi_sensor`): a made-up indoor sensor with 96 commands in 14 groups, and a simulated device behind the `virtual` port with changing readings, kept settings, a settings lock, a display with buttons, a certificate, a firmware update and a log.
- `block_transfers`: files and logs moved with repeated ordinary commands (blocks with an offset, or consecutive parts of a log) upload and download with progress and cancel.
- `max_data_first_packet` for multipart items whose first packet has less room, and `resync` for devices that stay in the middle of an unfinished transfer.
- Web UI: *Other address...* accepts any port name or PySerial URL, and `omniuart ui <protocol>` opens that protocol.
- Multipart messages for data items larger than one frame: a declarative top-level `multipart` section describes the first and following packet layouts of a write and of a read, the data limit per packet, and the whole-message, per-packet and running CRCs. `DeviceSession.send` splits a write given the whole value and sends it packet by packet with acknowledgement, and reads an item packet by packet, checking order, packet count, message id, total length and every CRC; a gap, mismatch or NAK ends it with a clear error instead of a timeout. It runs on the generic `TransferManager`, so progress, cancel and history work as for file transfers. The simulated devices store and serve multipart items, the dissector shows each packet's header fields, `send` accepts `data=@file` and `--output` for a read item, `run` scripts read and write large items, and the device dashboard has a *Large items* panel (Get/Set with progress, cancel and save) backed by `POST /api/device/{id}/multipart`. The example protocol is `examples/protocols/large_item_device.yaml` (#347).
- AsyncAPI documents as a protocol source: an `x-omniuart` extension vocabulary (on the document, each message and each payload property, with a JSON Schema in `schemas/x-omniuart.schema.json` generated from the models) carries framing, integrity, serial settings, message ids, shared-id discriminators, response and error reply ids, field wire types and command safety. `omniuart import asyncapi <file>` and catalogue discovery of AsyncAPI 2.x and 3.x files produce the same `ProtocolSpec` as the native format, and list every value that cannot be mapped instead of dropping it. `omniuart generate asyncapi` now writes the extensions, so exporting any bundled protocol and importing it again gives an equal protocol (#346).
- Response correlation: `correlate` (per command, or as a protocol-wide default) names request parameters that must equal the same-named response fields, so a stale or foreign response with a different transaction id, sequence number or address is skipped instead of being taken as the answer. Frames that are not the awaited response are collected in `Exchange.unsolicited` and passed to `DeviceSession(on_unsolicited=...)`, and `DeviceSession(matcher=...)` / `send(matcher=...)` accepts a custom predicate. An exchange that only ever sees non-matching frames is now a timeout ("no matching response") rather than an invalid response (#198).
- Resource limits (`omniuart.core.limits`, overridable with `OMNIUART_MAX_*` environment variables) on definition size, document nesting, frame size and field length, script steps and duration, replay duration, fuzz campaign size and webhook retries. A document that is too large or nested too deeply fails with a `ValueError` instead of exhausting memory or the stack; a declared frame length beyond the limit is no longer waited for; invalid YAML or JSON is now reported as `ValueError` everywhere (#211).
- Protocol conformance suite (`tests/conformance`): every command of every bundled protocol is checked for request round trip, boundary values and out-of-range refusal, integrity corruption, truncation, multi-frame streams and response round trip, and golden vectors (`golden/vectors.json`, regenerate with `PYTHONPATH=. python -m tests.conformance.generate_golden`) pin the exact bytes and decoded structures. 23 of 127 commands are recorded as strict expected failures (`KNOWN_GAPS`) because kit `syncBytes`/`lengthField` framing is not mapped by the kit adapter, delimited commands sharing an id cannot be told apart on decode, and one kit command id is wider than one byte (#209).
- Property-based codec tests with Hypothesis (round trip, chunking-invariant stream decoding, truncation, single-bit corruption, arbitrary bytes) and stream-safety tests for the generic simulator (every split point, byte-at-a-time, split headers, garbage and corrupt frames before valid ones, bounded buffer). `hypothesis` is a new dev dependency (#206, #210).
- Command `safety` metadata (`read_only`, `idempotent`, `mutating`, `destructive`; default `mutating`) in the protocol schema, with `CommandSpec.is_read_only` and `needs_confirmation`. A read-only session mode (`DeviceSession(read_only=True)`, `send --read-only`, `run --read-only`, the `read_only` connect option and a *Read-only* toolbar checkbox in the web and desktop UIs) refuses non-`read_only` commands and raw bytes before anything is written; `send` needs `--yes` for a `destructive` command; the web API returns `403` for a read-only refusal and `428` for a `mutating` or `destructive` send without `"confirm": true`; the web and desktop UIs ask for confirmation (#262).
- Integrity algorithms `crc16_ccitt_false`, `crc16_arc`, `crc16_dnp` and `fletcher16`, with `checksum-8`, `xor-8`, `xor8` and the kit `crc-16-*` spellings resolved to canonical names (`normalize_algorithm_name`, `resolve_algorithm`); checksum `transform` (`twos_complement`, `ones_complement`) and `carry_wrap` options; CRC widths 8 to 64 bits (#261).
- Added `BackgroundDevice` (`omniuart.core.background`), a thread-safe controller that lets GUI clients use `DeviceSession` and `ScriptRunner`, and `CatalogManager.resolve_script_protocol`, shared by the CLI and desktop app (#254).
- Replaced the in-memory `WindowsNamedPipeTransport` stub with a genuine Windows named-pipe client/server transport on the asyncio Proactor loop (connect retry, timeouts, partial reads, back-pressure, peer-disconnect detection) and added `WindowsNamedPipePair`; Windows-specific integration tests run in the existing windows-latest CI job (#194).
- Added `PtyTransport` and rebuilt `PtySerialPair` on real pseudo-terminal descriptors: raw non-blocking event-loop I/O, timeouts, partial reads, endpoint lifecycle, peer-close detection, and an openable `slave_pts_path` that PySerial can use. Previously the PTY was allocated but never connected to the transports (#195).
- Added `ScriptRunner` (`omniuart.core.runner`), a reusable script execution engine with ordered steps, delays, log steps, send/receive with timeouts, assertions (operators and kit-format aliases), `${variables}` with `save`, abort-or-continue handling, optional recording and a JSON report (#193).
- Added script-level `variables` and step-level `save` to the script schema (#193).
- Added `DeviceSession` (`omniuart.core.session`) which encodes a command, transmits it, and decodes the response with timeouts, recording and typed outcomes; used by the CLI and shared with future clients (#192).
- Added `FrameCodec` (`omniuart.core.codec`), a schema-driven frame encoder, decoder and stream resynchroniser shared by every component, with strict value encoding for all field types, `uint8`/`uint16`/`uint32` length fields honouring `includes`, and real CRC integrity (#189).
- Added the optional `framing.integrity.covers` setting (`after_header`, `full_frame`, `payload_only`) to the protocol schema (#189).
- Documented the normative wire format in the protocol schema specification (#189).

### Changed
- The catalogue and the kit adapters no longer refuse files because of a product name. Use `ignored_patterns` to hide files.
- Documentation lint uses [py-doc](https://github.com/markbac/py-doc): `py-doc lint . --strict` runs in a new `Docs Lint (py-doc)` CI job with Vale, configured by `py-doc.yml` (glossary, plain-language phrases, acronyms, structure rules) and `vale-rules.yml` (hex prefix, unit spacing, double hyphen, uppercase emphasis, contractions and vague requirement words carried over from the former `Embedded` and `Requirements` styles). The vendored Vale styles (`styles/`), `.vale.ini`, `.markdownlint.yaml`, `structure-rules.yaml` and `scripts/check_docs.py` are removed; the markdownlint settings are kept, commented out, in `py-doc.yml` until CI builds py-doc's tool container. Generated protocol pages (`docs/protocols`) are not linted. The docs now use British spelling throughout and long sentences are split.
- Logging uses [ctxlogkit](https://github.com/markbac/py-logkit), a new dependency installed from Git. The CLI (including `run` and `ui`), the web UI server, the desktop app and the simulator configure the `omniuart` logger once at start-up through `omniuart.core.logger.setup_logging`; library modules keep `logging.getLogger(__name__)`. Records still go to standard error and the rotating log file, now with host name and process ID, and the simulator no longer calls `logging.basicConfig` on the root logger.
- **BREAKING:** Commands are no longer tagged `dashboard` because their name contains `get`, `read`, `info`, `status`, `version`, `poll` or `ping` (so `set_target_temperature`, `forget_pairing` and `start_sweeping` were auto-run). Dashboard auto-run and auto-poll now run only commands explicitly marked `safety: read_only` (and, for the dashboard, tagged `dashboard`). Existing protocols must add `safety` and `tags`; the bundled native examples were updated and kit protocols, which carry no safety information, are `mutating` (#262).
- **BREAKING:** The native desktop app now performs real I/O. Connect opens the chosen serial port (or the explicit `virtual` simulated device) and reports failures instead of flipping to "Connected"; Disconnect closes it. Sending encodes with `FrameCodec`, transmits and shows the decoded response, timeout or error. The Script Runner tab uses the shared `ScriptRunner` and shows real per-step and per-assertion results. The Telemetry Plotter plots only numeric fields decoded from valid RX frames (no longer TX bytes or regex/byte guesses, and with a real-value axis), and Auto-Poll is limited to `dashboard`-tagged commands with defaulted parameters. The invented port list and hard-coded AT/Modbus macros and poll payloads were removed. This replaces the unsupported "real live RX" claim in 2.0.0 with behaviour that matches it (#254).
- **BREAKING:** The web API no longer returns fabricated data. `POST /api/send`, `POST /api/script/run` and `GET /api/dashboard/auto-run` execute through the shared session, codec and runner and need an open connection (`409` otherwise); unknown protocols, commands and scripts return `404`, invalid parameters `422`, no response `504`, and a failing device a failing result. `POST /api/serial/connect` validates the baud rate, opens a real transport and fails with `400` for a port that cannot be opened; new `POST /api/serial/disconnect` and `GET /api/serial/status` endpoints; `/api/serial/ports` no longer invents ports. The simulated device is the explicit `virtual` port and every response from it says `"simulated": true`. The web UI shows a real connect/disconnect result (#253).
- **BREAKING:** `omni-uart run` now really executes the script instead of printing its steps: choose `--port <port>` or `--virtual`, optionally `--protocol`, `--record` and `--report`. Exit status is 0 all passed, 1 a step failed, 2 invalid script or input, 3 transport error (#193).
- **BREAKING:** `omni-uart send` now really transmits. Pick a transport with `--port <port>` or `--virtual`; `--dry-run` is an explicit option and no longer the default, and running `send` with none of them is an error. Exit status is 0 on success, 1 for no or invalid response, 2 for invalid input, 3 for transport failure (#192).
- **BREAKING:** Protocol and script models reject unknown keys (`extra="forbid"`) instead of silently ignoring them, so a typo such as `comands` or `safty`, or an unsupported step type such as `repeat`, now fails at load time and in `lint` (#201).
- Catalogue discovery no longer searches hard-coded developer paths (`../uart-interface-schema-kit`, `d:/Antigravity/...`). Search directories come from the constructor, then `OMNIUART_PROTOCOL_PATH`/`OMNIUART_SCRIPT_PATH`, then the documented defaults. Listings are sorted deterministically, and a file shadowed by an earlier directory's file of the same name, or two files declaring the same protocol name, is reported in `CatalogManager.collisions`, the log and `catalog_summary()` instead of being dropped silently. A `--protocol-dir` CLI option and project config file are not implemented (#202, #203).
- `schemas/protocol.schema.json` and `schemas/script.schema.json` are now generated from the Pydantic models (`python -m omniuart.schema_export`) instead of being maintained by hand. A test fails if they drift, and that every bundled native example and script validates against them. The generated protocol schema is stricter than the old hand-written one (unknown keys rejected, every model field described) (#200).
- When the CI test job fails it now repeats the run and publishes the failing tests as a check annotation (readable through the API, unlike the raw logs), and annotates failures inline with `pytest-github-actions-annotate-failures` (#269).
- CI now fails on `ruff check` and `mypy src` (previously `|| true` and not run). The ruff rule set is the correctness families (`E`, `F`, `W`, `B`, `C4`); the style-only `I` and `UP` families are not enabled and need a separate cleanup. Fixed the 1 undefined name and every other finding, plus all 49 mypy errors (`byte_order()` in `core/crc.py` now narrows endianness for `int.to_bytes`). The kit-adapter test reads `examples/protocols` instead of an absent sibling checkout, so it runs on CI instead of skipping; the test matrix adds Python 3.13 on Linux. The `check_docs.py || true` step was removed because it was invoked without its required manifest and could never run (#269).

### Fixed
- Serial settings: the web UI shows the byte size, parity, stop bits and flow control of the open port, and warns when the selected protocol needs others. The connection state in the API includes them. `replay --protocol` opens the port with the settings of that protocol (#360).
- Kit protocols: `defaultBaudRate` is used instead of the first rate in the list, so M-Bus opens at 2400 baud instead of 300. `xon-xoff` flow control and `rts-toggle` transmit control are no longer dropped.
- Serial settings: an unknown parity, stop bits or flow control value is an error when the protocol loads. Before, a wrong flow control name meant no flow control.
- `rs485_rts_mode` and `rs485_turnaround_ms` now work on real ports, and `serial_config.timeout_ms` is the default response timeout.
- A device that refuses data (CTS off or XOFF) ends the write with an error, instead of blocking the connection for ever.
- RTS and DTR are set before a port opens, so a line that must stay off no longer pulses and resets the board.
- Text replies at 300 baud are read whole.
- `POST /api/serial/connect` without `baudrate` uses the rate of the protocol, and an unknown protocol is refused.
- The desktop app uses the flow control and RS-485 settings of the protocol, and its *Connect* button stays inside the window.
- Generated documents and `help` show the real parity: `8E1` was shown as `8N1.0`.
- Fuzzer: a text reply that matches a declared `error_patterns` entry is a refusal, telemetry is no longer taken as an answer, and a refused valid request has its own outcome, `REFUSED`. A mutated request counts as invalid only if it breaks the protocol, and the simulated device now rejects invalid lines in text protocols (#359).
- Web UI: the Comms Streamer and the Telemetry Plotter stopped without a message after an upload, because a packet that was sent as raw bytes could not be put in the live stream. Recorded frames now hold sent bytes as hexadecimal text, like received ones.
- The web UI shows text from a protocol file (command names, descriptions, ids, tags, parameter names, units, options and defaults) as plain text. Markup or quotes in these fields could run as script in the page, and a tag or command name with a quote broke tag filtering and sending.
- `fuzz` results on real hardware: an invalid request refused with a declared error reply (`error_replies`) counts as `CORRECTLY_REJECTED` instead of `UNEXPECTEDLY_ACCEPTED`; the port is opened with the protocol's byte size, parity, stop bits and flow control, not only its baud rate; and the invalid enum value vector uses an undeclared value that fits the field (it used 9999, which never fits, so the vector was never sent).
- The kit adapter now maps `sync-length-payload-crc` framing (`syncBytes` and `lengthField`) onto the native header, length and command id model when the wire layout is exactly representable: every message starts with an integer constant of one common size and the length is a plain 1, 2 or 4 byte field. The id is then a wire field only and no longer a duplicated parameter. Frames that need more (bytes between sync and length, repeated or self-counting lengths, escaping, trailing delimiters, messages without a leading id) are not approximated; a warning names the protocol and the blocker, and they remain recorded gaps in the conformance suite (#311).
- `omni-uart convert` now emits command and response ids, base types (`uint8` stays `uint8`), sizes, byte order, enum options, units, `min`/`max`/`scale`/`default` and `safety` (the last four as `x-omniuart` extension keys), custom CRC parameters and telemetry, and the kit adapter reads them back. The result is reloaded and compared with the original: if anything would be lost (framing `prefix`/`suffix`/`length`/`command_id`, binary command ids, and similar settings the kit schema has no place for) the command lists the lost values, writes nothing and exits 1 unless `--lossy` is given. The converted file is not guaranteed to pass `lint` against the kit schema, and none of the bundled examples converts without loss (#263).
- The local web UI rejects requests whose `Host` is not a loopback name (DNS rebinding) and requests or WebSocket upgrades carrying a foreign `Origin`; CORS now allows loopback origins on any port instead of only 8000; WebSocket cleanup no longer raises `KeyError`; `--host` values other than loopback addresses are replaced by `127.0.0.1` with a visible warning (previously only `0.0.0.0` and `::` were, silently). A start-up session token is not implemented (#268).
- `ATModemSimulator` answers a `CR LF`-terminated command once (blank lines are ignored, pipelined commands are each answered), replies `ERROR` to unknown commands and uses V.250 `CR LF result CR LF` framing. `ModbusRtuSimulator` verifies the request CRC (bad frames are dropped), consumes exactly one 8-byte request, ignores other slave addresses, and answers an out-of-range register count, an address overflow or an unsupported function with the proper exception frame instead of failing silently. The IoT telemetry simulator still uses a fixed frame; that is tracked in #207 (#264).
- `TelemetryBridge` no longer reports MQTT success without publishing: MQTT uses the optional `paho-mqtt` client (`pip install omni-uart[mqtt]`) and is reported as failed, with the reason in `bridge.errors`, when the client is missing or the broker is unreachable. Webhooks accept only `http`/`https`, retry with exponential backoff, report failures, and `dispatch_async` runs them off the event loop (#257).
- tkinter is now optional: `omni-uart ui --mode web`, the CLI and the web API import and run without it. Desktop mode prints an install hint and exits 2 when tkinter is missing instead of crashing with a traceback; `build_frame_payload` moved to `omniuart.core.codec` (still re-exported from `omniuart.desktop.views`) (#270).
- The kit adapter no longer invents a `ping` command for protocols that define none: stream-only protocols (NMEA 0183, COBS, M-Bus long frame) now have no commands. Kit `responses` are kept as device-initiated messages (`telemetry`) and shown by `info` and the generated docs. Message ids are normalised to integers where they look like one (a constant of `0x01` is found by `get_command_by_id(1)`), only the discriminator field defines the id (a later constant such as an `M` unit no longer overrides it) and other constant fields keep their value as a default; unused `EXCLUDED_*` constants were removed (#259).
- CRC of empty input now follows the configured model (`init`, reflection, `xorout`) instead of always returning 0 (`crc16_modbus` of nothing is `0xFFFF`); checksums and `none` are still 0 (#204).
- `CrcModel` validates width (multiple of 8, 8 to 64), that `poly`, `init`, `xorout` and `check` are integers that fit the width, a non-zero polynomial and boolean reflection flags, and verifies a declared `check` value against `b"123456789"` (#205).
- Loading a protocol now fails for an unknown integrity algorithm or an incomplete custom CRC model, instead of passing `lint` and failing when the first frame is built; about 17 of the bundled kit examples could not compute their own integrity field (#261).
- The kit adapter reads the custom CRC keys the kit schema defines (`widthBits`, `polynomial`, `initialValue`, `reflectInput`, `reflectOutput`, `finalXor`), `coverage`, `finalTransform` and `summationMode`; `valueEncoding` other than `binary` and `coverageEndMarker` are reported as unsupported (#260).
- Baud rates are no longer limited to eight values: any positive integer is accepted (non-standard rates log a warning), and the kit adapter no longer silently replaces unusual rates with 115200 (`dmx512` now loads at 250000 and `nmea0183` at 4800). Invalid rates raise instead of falling back. `STANDARD_BAUDRATES` replaces the duplicated inline sets (#258).
- `fuzz` accepts `--seed` for reproducible campaigns (the seed is in the report and summary) and spreads a limited `--vectors` budget across every command instead of exhausting the first few (#267).
- Transport reads now share one contract: `timeout_ms=0` polls instead of blocking forever (it did on `VirtualTransport` and `PipeTransport`), `None` waits, deadlines are absolute rather than restarted per chunk, partial data survives a timeout, and surplus bytes are kept. `HardwareSerialTransport.read` honours the per-call timeout, is cancellation-safe and flushes writes, and unknown `set_pin_state` names raise `ValueError` on every transport (#196, #265, #266).
- `load_protocol` and `load_script` no longer fail with `OSError: File name too long` when given a long inline JSON/YAML document (#193).
- Desktop and CLI frame builder now uses `FrameCodec`: it writes the real configured CRC instead of a 16-bit byte sum, honours the declared length field width, encodes `uint64` and `int64` as binary, and rejects invalid or out-of-range parameters instead of clamping them or sending `0x00` (#255).
- Kit-format commands no longer expose their discriminator (for example AT command text) as a required parameter on delimited protocols; constant fields now carry their `constValue` as the default (#255).
- `HardwareSerialTransport` applies the protocol's byte size, parity, stop bits and flow control, accepts PySerial URLs, and honours per-read timeouts (#192).
- Generic binary simulator and `VirtualTransport` no longer assume the command ID is at byte 4 or reply with a fixed frame: requests are parsed and identified by `FrameCodec`, responses are built from the protocol's `response` definitions, invalid or unanswerable frames are ignored, and the simulator replies once per frame instead of once per received byte (#190).
- Fuzzer now builds vectors with `FrameCodec` and reports explicit outcomes (`ACCEPTED`, `CORRECTLY_REJECTED`, `UNEXPECTEDLY_ACCEPTED`, `MALFORMED_RESPONSE`, `TIMEOUT`, `HANG`, `TRANSPORT_ERROR`) using a liveness probe to detect hangs; the `fuzz` CLI command exits non-zero unless every vector was handled correctly (#191).
- `VirtualTransport.read` keeps surplus bytes for the next read instead of discarding them, and the simulator ignores out-of-range parameters and abandons incomplete frames after an idle timeout (#191).
- The web *Comms Streamer* shows coloured TX and RX badges instead of the literal `<span class="badge-tx">` markup. The log is built from DOM nodes, so command names, hex and decoded fields from the device are still shown as plain text.
- Read-only dropdowns in the desktop app (protocol selector and filter, *Poll Command*, *Frequency*) use the dark field colour instead of near-white text on light grey.

## [2.0.0] - 2026-09-27

### Added
- Added Global Active Protocol selector dropdown in `ConnectionToolbar` defaulting to `None`, synced across all tabs, auto-filling baudrate, data bits, parity, stop bits from spec (#171, #173).
- Added multi-line multi-channel telemetry plotter with configurable command selector (`AT Ping`, `CSQ`, `CBC`, Modbus, active spec commands), frequency interval selector (`100 ms` to `5.0 s`), auto-polling controller timer (`▶ Start Auto-Poll` / `⏹ Stop Polling`), multi-line waveform rendering (`Line 1 Cyan`, `Line 2 Green`), dynamic statistical summary metrics (Min, Max, Avg, Latest), and channel legend badges (#172, #174, #179, #180).
- Overhauled GitHub Pages documentation site as a dedicated "About OmniUART" landing page with a structured MkDocs and npm AsyncAPI 2.6.0 protocol catalogue hub (#175, #176, #181, #182).

### Changed
- Connected Telemetry Plotter waveform chart directly to real live serial RX byte payloads, eliminating synthetic data (#177, #178).
- Updated static documentation generator fallback in `docs_generator.py` to serve root About OmniUART landing page and generate `protocols/index.html` (#181, #182).

## [1.9.0] - 2026-09-27

### Added
- Added dynamic serial port refresh button `🔄` to native desktop `ConnectionToolbar` and REST API `/api/ports` endpoint (#159).
- Added live stream session recording (`🔴 Record Stream`) and text log export (`💾 Export Log`) controls to `CommsStreamerView` (#160).
- Added IoT quick action macro shortcut buttons (`⚡ AT Ping`, `📶 Signal CSQ`, `🔋 Battery CBC`, `🌐 Network CREG?`, `⚙️ Modbus Read`) to `CommsStreamerView` (#161).

## [1.8.0] - 2026-09-27

### Added
- Added external protocol schema directory loading in `CatalogManager` relative to binary location and working directory (#149).
- Enhanced binary smoke test suite (`test_simulator_back_to_back.py`, `test_binary_smoke.py`) to test CLI, Web UI, Desktop UI, and Simulator against each other (#151).

### Changed
- Excluded protocol schemas and examples from embedded PyInstaller binary assets in `omniuart.spec` and packaged them as external editable release assets in release workflow (#150).

## [1.7.0] - 2026-09-27

### Added
- Added active protocol selector dropdown to Dashboard and `Command Catalog` views (#140).
- Enhanced Comms Streamer with dual raw hex and decoded semantic packet field view (#141).
- Bundled Virtual MCU Simulator executable (`omni-uart-simulator`) and `start-simulated-workspace.ps1` quickstart script in releases (#142).

### Fixed
- Fixed string discriminator formatting exception `ValueError: invalid format string` in frame payload builder (#139).

## [1.6.0] - 2026-09-27

### Added
- Integrated Vale, Markdownlint, `.vale.ini`, `.markdownlint.yaml`, and `Embedded` style rules from `docs-check` into `scripts/check_docs.py` and CI pipeline (#133).

### Fixed
- Fixed FastAPI Web UI server launcher to enforce strict `127.0.0.1` loopback binding (#131).
- Fixed desktop frame payload builder with parameter min/max range bounds checking and numeric type casting safety (#132).

## [1.5.0] - 2026-09-27

### Added
- Created root `CHANGELOG.md` adhering to the Keep a Changelog 1.1.0 specification (#125, #126).
- Implemented CORS security middleware restricting Web UI access to local loopback origins (#128).
- Created `SECURITY.md` detailing security architecture, CORS middleware, input sanitization, and vulnerability reporting procedures (#128).
- Updated README.md and documentation suite to reflect the 3 dedicated standalone executables (CLI, Web UI, Native Desktop UI) and security controls (#129).

### Changed
- Refactored `scripts/generate_release_notes.py` to output Keep a Changelog 1.1.0 complaint markdown sections (`Added`, `Changed`, `Fixed`, `Security`) (#127).

### Security
- Enforced strict CORS origin controls (`http://127.0.0.1:8000`, `http://localhost:8000`) and loopback binding on FastAPI Web UI server (#128).

## [1.4.0] - 2026-09-27

### Added
- Implemented 100% native standalone Tkinter/TTK Desktop GUI application (`omni-uart-desktop`) replacing PyWebView wrapper (#119).
- Added Physical Serial Connection Toolbar with port selection, baud rates up to 921600 bps, parity, stop bits, and live connection status indicator (#120).
- Built native `Command Catalog` Treeview with dynamic parameter form controls, discriminator tags, and physical unit labels (`°C`, `mV`, `hPa`) (#121).
- Added real-time Canvas Telemetry Line Plotter tab, Automation Script Runner tab, and Raw Comms Streamer tab (#122).
- Added native desktop unit tests (`test_desktop_native.py`) (#123).

### Changed
- Updated `desktop_main.py` entrypoint and PyInstaller build spec (`omniuart.spec`) to package native Tkinter GUI without PyWebView overhead (#123).

## [1.3.0] - 2026-09-27

### Added
- Added automated issue-based release notes generator script (`scripts/generate_release_notes.py`) to release workflow (#115-#117).

## [1.2.0] - 2026-09-27

### Added
- Added PyInstaller compilation and runtime startup smoke tests to CI pipeline (`.github/workflows/ci.yml`) and release workflow (`.github/workflows/release.yml`) (#111-#113).
- Created 3 dedicated entrypoint modules and standalone binary targets (`omni-uart-cli`, `omni-uart-web`, `omni-uart-desktop`) (#108-#110).

## [1.1.1] - 2026-09-27

### Fixed
- Fixed PyInstaller frozen binary uvicorn app instance import error (`ModuleNotFoundError: No module named 'omniuart.ui'`, Issue #106).

## [1.1.0] - 2026-09-27

### Added
- Added PyWebView desktop window launcher and `--mode desktop` CLI flag (#102-#104).

## [1.0.0] - 2026-09-27

### Added
- Initial release of OmniUART schema-driven protocol engine with interactive CLI, batch runner, and FastAPI Web UI.

[2.0.0]: https://github.com/markbac/omni-uart/compare/v1.9.0...v2.0.0
[1.9.0]: https://github.com/markbac/omni-uart/compare/v1.8.0...v1.9.0
[1.6.0]: https://github.com/markbac/omni-uart/compare/v1.5.0...v1.6.0
[1.5.0]: https://github.com/markbac/omni-uart/compare/v1.4.0...v1.5.0
[1.4.0]: https://github.com/markbac/omni-uart/compare/v1.3.0...v1.4.0
[1.3.0]: https://github.com/markbac/omni-uart/compare/v1.2.0...v1.3.0
[1.2.0]: https://github.com/markbac/omni-uart/compare/v1.1.1...v1.2.0
[1.1.1]: https://github.com/markbac/omni-uart/compare/v1.1.0...v1.1.1
[1.1.0]: https://github.com/markbac/omni-uart/compare/v1.0.0...v1.1.0
[1.0.0]: https://github.com/markbac/omni-uart/releases/tag/v1.0.0
