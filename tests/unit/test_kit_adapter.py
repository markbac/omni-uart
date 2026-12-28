"""Unit tests for kit_adapter parsing uart-interface-schema-kit protocol specifications."""

from pathlib import Path

from omniuart.core.models import ProtocolSpec, load_protocol

KIT_EXAMPLES_DIR = Path(__file__).resolve().parents[2] / "examples" / "protocols"


def test_load_all_kit_examples() -> None:
    """Verify that all kit protocol examples load successfully into ProtocolSpec."""
    assert KIT_EXAMPLES_DIR.exists(), "examples/protocols is part of the repository"
    json_files = list(KIT_EXAMPLES_DIR.glob("*.json"))
    assert len(json_files) >= 25, "Expected at least 25 kit example protocol files"

    loaded_count = 0
    for file_path in json_files:
        proto = load_protocol(file_path)
        assert isinstance(proto, ProtocolSpec)
        assert proto.metadata.name
        assert proto.serial_config.baudrate > 0
        assert proto.commands or proto.telemetry  # stream-only protocols have no commands
        loaded_count += 1

    assert loaded_count >= 28, f"Expected at least 28 valid kit protocols, loaded {loaded_count}"
