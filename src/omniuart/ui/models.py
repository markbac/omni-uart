"""UI Request & Response Models for FastAPI Endpoints."""

from __future__ import annotations

from typing import Any, Dict, Optional
from pydantic import BaseModel, Field


class CommandRequest(BaseModel):
    """Payload model for sending protocol command."""
    command: str
    params: Dict[str, Any] = {}
    confirm: bool = Field(default=False, description="Must be true to send a mutating or destructive command")


class SerialConnectRequest(BaseModel):
    """Payload model for establishing serial port connection."""
    port: str = Field(min_length=1, description="Serial port name or PySerial URL, or 'virtual' for the labelled simulated device")
    baudrate: Optional[int] = Field(default=None, gt=0, le=4_000_000, description="Overrides the rate of the protocol (default: from the protocol, else 115200)")
    rts: bool = True
    dtr: bool = True
    read_only: bool = Field(default=False, description="Refuse every command that is not marked safety: read_only")
    protocol: Optional[str] = Field(default=None, description="Protocol whose byte size, parity, stop bits and flow control the port uses, or that the simulated device implements (required when port is 'virtual')")


class TransferRequest(BaseModel):
    """Payload for starting a file transfer from a dashboard transfer widget."""
    widget_ref: str = Field(min_length=1, description="field_ref of the file_transfer or firmware_update widget")
    file_name: str = Field(min_length=1)
    data_base64: str = Field(description="The file's bytes, base64 encoded")
    confirm: bool = Field(default=False, description="Must be true for a transfer that changes the device")


class MultipartRequest(BaseModel):
    """Payload for writing or reading a multipart item (larger than one frame) from the dashboard (#347)."""
    command: str = Field(min_length=1, description="A command that uses a multipart definition")
    params: Dict[str, Any] = Field(default_factory=dict, description="The command's other parameters (for example a data item id)")
    data_base64: Optional[str] = Field(default=None, description="The whole value to write, base64 encoded (writes only)")
    confirm: bool = Field(default=False, description="Must be true to write an item that changes the device")
