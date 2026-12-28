"""Files and logs moved with repeated ordinary commands (:class:`~omniuart.core.models.BlockTransferSpec`).

:class:`BlockTransfer` has the same shape as :class:`~omniuart.core.multipart.MultipartTransfer`
(``manager``, ``progress``, ``cancel``, ``write``, ``read``), so a front end runs both the same way.
"""

from __future__ import annotations

import asyncio
from typing import TYPE_CHECKING, Any, List, Mapping, Optional, Union

from omniuart.core.codec import CodecError
from omniuart.core.models import CommandSpec, ProtocolSpec
from omniuart.core.multipart import MultipartOutcome
from omniuart.core.transfer import TransferChunk, TransferManager, TransferMetadata, TransferState

if TYPE_CHECKING:
    from omniuart.core.session import Exchange, SerialSession


class BlockTransfer:
    """Write or read one file over an open session, block by block, with progress and cancel."""

    def __init__(self, spec: ProtocolSpec, command: Union[str, CommandSpec], manager: Optional[TransferManager] = None) -> None:
        cmd = command if isinstance(command, CommandSpec) else spec.get_command(command)
        definition = spec.block_transfer_for(cmd) if cmd is not None else None
        if cmd is None or definition is None:
            raise CodecError(f"command '{command}' does not use a block transfer definition")
        self.spec = spec
        self.command = cmd
        self.definition = definition
        self.direction: str = definition.direction
        self.manager = manager or TransferManager()
        self._cancel = asyncio.Event()

    @property
    def progress(self) -> Any:
        return self.manager.progress

    def cancel(self) -> None:
        """Stop before the next block."""
        self._cancel.set()

    def _end(self, state: TransferState, error: Optional[str], status: str, blocks: int, exchanges: List["Exchange"]) -> MultipartOutcome:
        if state is TransferState.CANCELLED:
            self.manager.cancel("cancelled")
        else:
            self.manager.abort(error or "failed")
        return MultipartOutcome(self.direction, state, self.manager.progress, blocks, b"", error, status, exchanges)

    async def write(self, session: "SerialSession", params: Optional[Mapping[str, Any]] = None, value: bytes = b"") -> MultipartOutcome:
        """Send ``value`` block by block. A block is repeated only when no valid reply came, never after a refusal."""
        from omniuart.core.session import ExchangeStatus

        bt = self.definition
        if self.direction != "write" or bt.block_size is None:
            raise CodecError(f"command '{self.command.name}' is a block read, not a write")
        manager = self.manager
        manager.capabilities.max_chunk_size = manager.capabilities.min_chunk_size = bt.block_size
        ok, err = manager.prepare_upload(TransferMetadata(file_name=bt.name, total_size=len(value)), value, chunk_size=bt.block_size)
        if not ok or not value:
            return self._end(TransferState.FAILED, err or "the file is empty", ExchangeStatus.INVALID_RESPONSE.value, 0, [])
        manager.start_transfer()
        exchanges: List["Exchange"] = []
        for chunk in manager._chunks:
            if self._cancel.is_set():
                return self._end(TransferState.CANCELLED, "cancelled", "cancelled", chunk.sequence_number, exchanges)
            data = chunk.data if bt.pad is None else chunk.data.ljust(bt.block_size, bytes([bt.pad]))
            request = {**(params or {}), bt.data_param: data}
            if bt.offset_param:
                request[bt.offset_param] = chunk.offset
            for attempt in range(bt.retries + 1):
                exchange = await session.send(self.command, request, multipart=False)
                exchanges.append(exchange)
                if exchange.ok or exchange.status in (ExchangeStatus.DEVICE_ERROR, ExchangeStatus.TRANSPORT_ERROR):
                    break
                manager.progress.retries_count += attempt < bt.retries
            if not exchange.ok:
                message = f"block {chunk.sequence_number + 1} of {len(manager._chunks)}: {exchange.error}"
                return self._end(TransferState.FAILED, message, exchange.status.value, chunk.sequence_number, exchanges)
            manager.get_next_chunks()
            manager.acknowledge_chunk(chunk.sequence_number)
        manager.verify_and_commit()
        return MultipartOutcome("write", manager.state, manager.progress, len(manager._chunks), b"", manager.progress.error_message, "ok", exchanges)

    async def read(self, session: "SerialSession", params: Optional[Mapping[str, Any]] = None) -> MultipartOutcome:
        """Ask for the size, then for consecutive parts until that many bytes have arrived."""
        from omniuart.core.session import ExchangeStatus

        bt = self.definition
        if self.direction != "read" or bt.size_command is None:
            raise CodecError(f"command '{self.command.name}' is a block write, not a read")
        manager = self.manager
        invalid = ExchangeStatus.INVALID_RESPONSE.value
        first = await session.send(bt.size_command, {})
        exchanges: List["Exchange"] = [first]
        if not first.ok:
            return self._end(TransferState.FAILED, f"size: {first.error}", first.status.value, 0, exchanges)
        total = int(first.fields[bt.size_field])
        if total == 0:
            manager.state = manager.progress.state = TransferState.COMPLETED
            return MultipartOutcome("read", TransferState.COMPLETED, manager.progress, 0, b"", None, "ok", exchanges)
        ok, err = manager.prepare_download(TransferMetadata(file_name=bt.name, total_size=total))
        if not ok:
            return self._end(TransferState.FAILED, err, invalid, 0, exchanges)
        data = bytearray()
        part = 0
        while len(data) < total:
            if self._cancel.is_set():
                return self._end(TransferState.CANCELLED, "cancelled", "cancelled", part, exchanges)
            exchange = await session.send(self.command, dict(params or {}), multipart=False)
            exchanges.append(exchange)
            if not exchange.ok:
                return self._end(TransferState.FAILED, f"part {part + 1}: {exchange.error}", exchange.status.value, part, exchanges)
            raw = exchange.fields.get(bt.data_field, "")
            body = bytes.fromhex(raw) if isinstance(raw, str) else bytes(raw)
            if not body or len(data) + len(body) > total:
                return self._end(TransferState.FAILED, f"part {part + 1}: {len(body)} byte(s) after {len(data)} of {total}", invalid, part, exchanges)
            manager.receive_chunk(TransferChunk(part, len(data), len(body), body))
            data.extend(body)
            part += 1
        manager.finish_download()
        return MultipartOutcome("read", manager.state, manager.progress, part, bytes(data), manager.progress.error_message, "ok", exchanges)


__all__ = ["BlockTransfer"]
