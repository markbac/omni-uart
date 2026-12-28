"""The simulated ``IoTMultiSensor`` (``examples/protocols/iot_multi_sensor.yaml``).

The other simulated devices answer with default values. This one keeps its settings, measures air
that changes, has a display with two buttons, and takes a firmware update step by step, so the
whole web UI can be tried without hardware.
"""

from __future__ import annotations

import math
import time
from typing import Any, Callable, Dict, List, Mapping, Optional

from omniuart.core.codec import FrameCodec, validate_fields
from omniuart.core.models import CommandSpec, ProtocolSpec
from omniuart.core.multipart import MultipartDevice, device_reply

UNKNOWN_ITEM, LOCKED, BAD_VALUE, NOT_NOW = 0xE1, 0xE2, 0xE3, 0xE4
LOG_PART = 200
REPORT_SECONDS = 5.0

_SETTINGS: Dict[str, Any] = {
    "device_name": "Meeting room",
    "location": "First floor",
    "temperature_offset": 0.0,
    "humidity_offset": 0.0,
    "co2_alarm_limit": 1400,
    "fan_mode": 1,
    "presence_sensitivity": 70,
    "detection_range": 6.0,
    "empty_delay": 30,
    "status_light": 1,
    "red": 0,
    "green": 160,
    "blue": 80,
    "time_zone_hours": 0,
    "time_zone_minutes": 0,
    "display_brightness": 80,
    "temperature_unit": 0,
    "temperature_alarm_limit": 35.0,
    "alarm_sound": 1,
    "alarm_volume": 40,
    "low_power_mode": 0,
    "measurement_interval": 10,
    "wifi_name": "Example-WiFi",
    "wifi_password": "",
    "server_address": "sensors.example.com",
    "automatic_reports": 0,
    "settings_lock": 0,
}


class Refused(Exception):
    """The device answers with this error reply."""

    def __init__(self, reply: int) -> None:
        super().__init__(hex(reply))
        self.reply = reply


class MultiSensorDevice:
    """One sensor. ``now`` is the time in seconds since 1970 (replaced in tests)."""

    def __init__(self, spec: ProtocolSpec, now: Callable[[], float] = time.time) -> None:
        self.spec = spec
        self.now = now
        self.codec = FrameCodec(spec)
        self.certificates = MultipartDevice(spec)
        self.settings = dict(_SETTINGS)
        self.started = now()
        self.clock_offset = 0.0
        self.version = "2.4.0"
        self.page = 0
        self.silenced = False
        self.self_test = 0
        self.update_allowed = False
        self.image: Optional[bytearray] = None
        self.log: List[str] = []
        self.log_position = 0
        self.last_report = now()
        self._log("started")

    # ---- the link

    def handle(self, request: bytes) -> bytes:
        """The bytes the sensor sends back for ``request``."""
        out = bytearray()
        for frame in self.codec.extract_frames(request, direction="request")[0]:
            cmd = self.spec.get_command(frame.name or "")
            if not frame.ok or cmd is None:
                if frame.message_id is not None and frame.integrity_received == frame.integrity_calculated:
                    out += self.codec.encode_message(BAD_VALUE if cmd else UNKNOWN_ITEM, b"")
                continue  # a damaged request gets no answer
            out += self._report()
            try:
                out += self._answer(cmd, frame.fields)
            except Refused as refused:
                out += self.codec.encode_message(refused.reply, b"")
        return bytes(out)

    def _answer(self, cmd: CommandSpec, fields: Mapping[str, Any]) -> bytes:
        if cmd.safety != "read_only":
            if self.settings["settings_lock"] and cmd.name not in ("set_settings_lock", "press_button"):
                raise Refused(LOCKED)
            if validate_fields(cmd.parameters, fields):
                raise Refused(BAD_VALUE)
        if self.spec.multipart_for(cmd) is not None:
            return device_reply(self.certificates, self.codec, cmd, fields)
        if cmd.name in ("restart", "install_firmware"):
            self._restart(cmd.name == "install_firmware")
            return b""  # it restarts at once and never answers
        if cmd.safety == "read_only":
            if cmd.name == "get_event_log_size":
                self.log_position = 0
            values = self.read_log() if cmd.name == "read_event_log" else self.values()
            assert cmd.response is not None
            return self.codec.encode_response(cmd, {f.name: values[f.name] for f in cmd.response.fields})
        self._write(cmd.name, {k: v for k, v in fields.items() if k != "item"})
        return self.codec.encode_response(cmd, {})

    def _report(self) -> bytes:
        """An automatic report, when one is due. It travels in front of the next reply."""
        if not self.settings["automatic_reports"] or self.now() - self.last_report < REPORT_SECONDS:
            return b""
        self.last_report = self.now()
        values = self.values()
        return self.codec.encode_telemetry("air_report", {k: values[k] for k in ("temperature", "humidity", "co2", "presence")})

    # ---- measurements

    def values(self) -> Dict[str, Any]:
        """Every value that can be read. The room fills and empties in a cycle of two minutes."""
        s, now = self.settings, self.now()

        def wave(period: float, shift: float = 0.0) -> float:
            return math.sin(2 * math.pi * now / period + shift)

        near = 2.4 + 1.6 * wave(37)
        occupied = now % 120 < 80 and near <= s["detection_range"]
        moving = occupied and now % 20 < 8
        temperature = 21.8 + 0.7 * wave(300) + 0.05 * wave(7) + s["temperature_offset"]
        humidity = min(100.0, max(0.0, 46 + 5 * wave(420, 1) + 0.3 * wave(11) + s["humidity_offset"]))
        gamma = math.log(max(humidity, 1) / 100) + 17.62 * temperature / (243.12 + temperature)
        co2 = round(820 + 260 * wave(240, 2) + 12 * wave(9))
        pm = 6 + 3 * wave(180, 0.5) + 0.4 * wave(13)
        voc = round(105 + 30 * wave(200, 1.5))
        battery = max(5, 87 - int((now - self.started) / 3600))
        found = {
            **s,
            "serial_number": "MS-2026-00042",
            "model": "Multi Sensor",
            "firmware_version": self.version,
            "hardware_version": "C",
            "temperature": temperature,
            "humidity": humidity,
            "pressure": 1013.2 + 4 * wave(900),
            "dew_point": 243.12 * gamma / (17.62 - gamma),
            "co2": co2,
            "voc_index": voc,
            "nox_index": 2,
            "pm1": pm * 0.7,
            "pm2_5": pm,
            "pm10": pm * 1.4,
            "air_quality": (co2 > 1000) + (co2 > 1400) + (co2 > 2000),
            "presence": int(occupied),
            "movement": 0 if not occupied else 2 if moving else 1,
            "distance": near if occupied else 0.0,
            "people_count": (1 + (now % 120 > 40)) if occupied else 0,
            "breathing_rate": round(14 + 2 * wave(50)) if occupied and not moving else 0,
            "light_level": 340 + 60 * wave(600),
            "colour_temperature": round(4000 + 300 * wave(600)),
            "sound_level": (44 if occupied else 31) + 3 * wave(5),
            "clock": int(now + self.clock_offset),
            "uptime": int(now - self.started),
            "battery_level": battery,
            "battery_voltage": 3.3 + 0.9 * battery / 100,
            "power_source": 0,
            "signal_strength": round(-58 + 4 * wave(60)),
            "ip_address": "192.0.2.42",
            "self_test_result": self.self_test,
            "size": len(self._log_bytes()),
        }
        found["alarm_state"] = 1 if co2 >= s["co2_alarm_limit"] else 2 if temperature >= s["temperature_alarm_limit"] else 3 if battery < 10 else 0
        found = {k: round(v, 2) if isinstance(v, float) else v for k, v in found.items()}
        found["line_1"], found["line_2"] = (line[:16].ljust(16) for line in self._display(found))
        return found

    def _display(self, v: Mapping[str, Any]) -> List[str]:
        if v["alarm_state"] and not self.silenced:
            return [["", "CO2 HIGH", "TEMPERATURE HIGH", "BATTERY LOW"][v["alarm_state"]], "Hold B: silence"]
        fahrenheit = v["temperature_unit"] == 1
        degrees = v["temperature"] * 1.8 + 32 if fahrenheit else v["temperature"]
        pages = [
            ["Temperature", f"{degrees:.1f} {'F' if fahrenheit else 'C'}   {v['humidity']:.0f}% RH"],
            ["Air quality", f"{['Good', 'Fair', 'Poor', 'Very poor'][v['air_quality']]}  {v['co2']} ppm"],
            ["Presence", f"Occupied  {v['distance']:.1f} m" if v["presence"] else "Empty"],
            ["Battery", f"{v['battery_level']}%  {v['battery_voltage']:.2f} V"],
        ]
        return pages[self.page % len(pages)]

    # ---- changes

    def _write(self, name: str, values: Dict[str, Any]) -> None:
        if name.startswith("set_") and name != "set_clock":
            self.settings.update(values)
            self.silenced = False
            self._log(f"{name[4:]} changed")
        elif name == "set_clock":
            self.clock_offset = values["clock"] - self.now()
            self._log("clock set")
        elif name == "press_button":
            self._press(values["button"], values["press"])
        elif name == "allow_update":
            self.update_allowed = True
        elif name == "erase_update_storage":
            if not self.update_allowed:
                raise Refused(NOT_NOW)
            self.image = bytearray()
            self._log("update storage erased")
        elif name == "write_firmware_image":
            self._store(values["offset"], bytes.fromhex(values["data"]))
        elif name == "clear_event_log":
            self.log.clear()
            self.log_position = 0
        elif name == "run_self_test":
            self.self_test = 1
            self._log("self-test passed")
        elif name == "factory_reset":
            self.settings = dict(_SETTINGS)
            self.certificates.items.clear()
            self._log("factory reset")
        else:
            self._log(name.replace("_", " "))  # calibrate_co2, test_buzzer

    def _press(self, button: int, press: int) -> None:
        if press and button:
            self.silenced = True
        elif press:
            self.settings["temperature_unit"] ^= 1
        else:
            self.page += -1 if button else 1

    def _store(self, offset: int, block: bytes) -> None:
        if self.image is None or offset > len(self.image):
            raise Refused(NOT_NOW)
        self.image[offset : offset + len(block)] = block  # a repeated block replaces itself

    def _restart(self, install: bool) -> None:
        if install:
            if not self.update_allowed or not self.image:
                raise Refused(NOT_NOW)
            major, minor, _ = self.version.split(".")
            self.version = f"{major}.{int(minor) + 1}.0"
            self._log(f"firmware {self.version} installed")
        self.started = self.now()
        self.update_allowed, self.image, self.page, self.silenced = False, None, 0, False
        self._log("started")

    # ---- the log

    def _log(self, text: str) -> None:
        stamp = time.strftime("%Y-%m-%d %H:%M:%S", time.gmtime(self.now() + self.clock_offset))
        self.log.append(f"{stamp} {text}")
        del self.log[:-200]

    def _log_bytes(self) -> bytes:
        return "".join(line + "\n" for line in self.log).encode("utf-8")

    def read_log(self) -> Dict[str, Any]:
        part = self._log_bytes()[self.log_position : self.log_position + LOG_PART]
        if not part:
            raise Refused(NOT_NOW)
        self.log_position += len(part)
        return {"data": part}


def simulated_device(spec: ProtocolSpec) -> Optional[MultiSensorDevice]:
    """The device that simulates ``spec`` in detail, or ``None`` for the default answers."""
    return MultiSensorDevice(spec) if spec.metadata.name == "IoTMultiSensor" else None


__all__ = ["MultiSensorDevice", "simulated_device"]
