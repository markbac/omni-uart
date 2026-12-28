"""Connection state for the web API: one real (or explicitly simulated) link shared by all requests."""

from __future__ import annotations

import asyncio
from contextlib import asynccontextmanager
from typing import Any, AsyncIterator, Dict, Optional

from omniuart.core.multi_sensor import simulated_device
from omniuart.core.recorder import SessionRecorder
from omniuart.core.session import DeviceSession
from omniuart.core.models import ProtocolSpec, SerialConfig
from omniuart.core.transport import AsyncTransport, HardwareSerialTransport, VirtualTransport

VIRTUAL_PORT = "virtual"


class NotConnectedError(RuntimeError):
    """Raised when a request needs a link but none has been opened."""


class ConnectionManager:
    """Owns the transport opened by ``/api/serial/connect`` and hands out sessions bound to it.

    A real port keeps one transport open across requests. The ``virtual`` port is an explicit,
    labelled simulation: each request gets a fresh simulated device for the protocol in use, and
    every API response says ``"simulated": true``. Only the items written to it as multipart
    messages are kept for the life of the connection, so a Set can be read back with a Get (#347).
    A device that is simulated in detail (``omniuart.core.multi_sensor``) keeps all its state.
    """

    def __init__(self) -> None:
        self.transport: Optional[AsyncTransport] = None
        self.virtual = False
        self.port: Optional[str] = None
        self.baudrate = 115200
        self.rts = True
        self.dtr = True
        self.read_only = False
        self.serial_config: Optional[SerialConfig] = None
        self.protocol: Optional[str] = None  # the protocol whose serial settings the link uses
        self.lock = asyncio.Lock()
        self._multipart_devices: Dict[str, Any] = {}
        self._simulated: Dict[str, Any] = {}

    @property
    def connected(self) -> bool:
        return self.virtual or (self.transport is not None and self.transport.is_open)

    def state(self) -> Dict[str, Any]:
        """The link and the settings it was opened with. Selecting another protocol does not change them."""
        used = self.serial_config or SerialConfig(baudrate=self.baudrate)
        return {
            "connected": self.connected,
            "port": self.port,
            "baudrate": self.baudrate,
            "rts": self.rts,
            "dtr": self.dtr,
            "read_only": self.read_only,
            "simulated": self.virtual,
            "protocol": self.protocol,
            "bytesize": used.bytesize,
            "parity": used.parity,
            "stopbits": used.stopbits,
            "flow_control": used.flow_control,
        }

    async def connect(
        self,
        port: str,
        baudrate: int,
        rts: bool,
        dtr: bool,
        read_only: bool = False,
        serial_config: Optional[SerialConfig] = None,
        protocol: Optional[str] = None,
    ) -> None:
        """Open ``port`` (replacing any open link). Raises on failure and leaves the manager disconnected (#326).

        ``serial_config`` gives the byte size, parity, stop bits and flow control; ``baudrate`` overrides its rate (#360).
        """
        async with self.lock:
            await self._disconnect_unlocked()
            if port == VIRTUAL_PORT:
                self.virtual = True
            else:
                transport = HardwareSerialTransport(port, baudrate=baudrate, serial_config=serial_config)
                await transport.open()  # raises if the port does not exist or cannot be opened
                try:
                    await transport.set_pin_state("rts", rts)
                    await transport.set_pin_state("dtr", dtr)
                except Exception:  # noqa: BLE001 - not every port or URL handler supports modem lines
                    pass
                self.transport = transport
            self.port, self.baudrate, self.rts, self.dtr, self.read_only = port, baudrate, rts, dtr, read_only
            self.serial_config, self.protocol = serial_config, protocol

    async def disconnect(self) -> None:
        """Close the open link taking self.lock to avoid interrupting active requests (#326)."""
        async with self.lock:
            await self._disconnect_unlocked()

    async def _disconnect_unlocked(self) -> None:
        if self.transport is not None:
            try:
                await self.transport.close()
            finally:
                self.transport = None
        self.virtual = False
        self.port = None
        self.read_only = False
        self.serial_config = self.protocol = None
        self._multipart_devices.clear()
        self._simulated.clear()

    def session(self, spec: ProtocolSpec, recorder: Optional[SessionRecorder] = None) -> DeviceSession:
        """A session for ``spec`` on the current link."""
        if self.virtual:
            transport = VirtualTransport(spec, latency_ms=1.0, jitter_ms=0.0)
            if spec.metadata.name not in self._simulated:
                self._simulated[spec.metadata.name] = simulated_device(spec)
            transport.device = self._simulated[spec.metadata.name]
            if spec.multipart:
                from omniuart.core.multipart import MultipartDevice

                device = self._multipart_devices.get(spec.metadata.name)
                if device is None or device.spec is not spec:
                    device = self._multipart_devices[spec.metadata.name] = MultipartDevice(spec)
                transport._multipart_device = device
            return DeviceSession(spec, transport, recorder=recorder, read_only=self.read_only)
        if self.transport is None or not self.transport.is_open:
            raise NotConnectedError("No serial connection. Connect a port first (POST /api/serial/connect).")
        return DeviceSession(spec, self.transport, recorder=recorder, read_only=self.read_only)

    @asynccontextmanager
    async def use(self, spec: ProtocolSpec, recorder: Optional[SessionRecorder] = None) -> AsyncIterator[DeviceSession]:
        """Exclusive use of the link for one request; the shared transport is left open afterwards."""
        session = self.session(spec, recorder)
        async with self.lock:
            if self.virtual:
                await session.open()
            try:
                yield session
            finally:
                if self.virtual:
                    await session.close()
