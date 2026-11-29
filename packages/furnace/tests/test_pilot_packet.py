"""Packet contents and refusal behavior; authored bytes, no installer execution."""

import hashlib
import importlib.util
import json
import zipfile
from pathlib import Path

import pytest

spec = importlib.util.spec_from_file_location(
    "pilot_packet", Path(__file__).resolve().parents[3] / "scripts/package_pilot.py"
)
assert spec and spec.loader
builder = importlib.util.module_from_spec(spec)
spec.loader.exec_module(builder)


@pytest.fixture
def inputs(tmp_path):
    packet = tmp_path / "packet"
    packet.mkdir()
    binary = tmp_path / "Furnace-test-windows-x64.exe"
    binary.write_bytes(b"authored installer fixture, not executable")
    identity = {
        "file": binary.name,
        "commit": "fixture",
        "sha256": hashlib.sha256(binary.read_bytes()).hexdigest(),
    }
    (packet / "installer-identity.json").write_text(json.dumps(identity))
    info = tmp_path / "installer.json"
    info.write_text(json.dumps({**identity, "bytes": binary.stat().st_size, "source_dirty": False}))
    for name in builder.PARTICIPANT_FILES.values():
        (packet / name).write_text("blank participant input\n")
    (packet / "clean-account-install.md").write_text(binary.name + "\n" + identity["sha256"])
    (packet / "facilitator-notes.md").write_text("answer key must stay separate")
    (packet / ".env").write_text("authored secret fixture, must not be copied")
    license_file = tmp_path / "LICENSE"
    license_file.write_bytes(b"project notice")
    return info, tmp_path / "out/pilot.zip", packet, license_file


def test_packet_contains_exact_installer_and_participant_inputs_only(inputs):
    out = builder.package(*inputs)
    with zipfile.ZipFile(out) as archive:
        assert "facilitator-notes.md" not in archive.namelist()
        assert ".env" not in archive.namelist()
        assert set(archive.namelist()) == {
            *builder.PARTICIPANT_FILES,
            "Furnace-test-windows-x64.exe",
            "installer.json",
            "LICENSE.txt",
            "START-HERE.txt",
            "SHA256SUMS",
        }
        assert (
            archive.read("Furnace-test-windows-x64.exe")
            == (inputs[0].parent / "Furnace-test-windows-x64.exe").read_bytes()
        )
        for line in archive.read("SHA256SUMS").decode().splitlines():
            digest, name = line.split("  ")
            assert hashlib.sha256(archive.read(name)).hexdigest() == digest
        assert archive.read("results.txt") == (inputs[2] / "results.txt").read_bytes()
    assert (
        out.with_suffix(".zip.sha256")
        .read_text()
        .startswith(hashlib.sha256(out.read_bytes()).hexdigest())
    )


def test_modified_installer_is_refused_before_any_packet_is_created(inputs):
    (inputs[0].parent / "Furnace-test-windows-x64.exe").write_bytes(b"changed")
    with pytest.raises(ValueError, match="bytes"):
        builder.package(*inputs)
    assert not inputs[1].exists()


def test_existing_packet_is_preserved(inputs):
    inputs[1].parent.mkdir()
    inputs[1].write_bytes(b"existing review artifact")
    with pytest.raises(FileExistsError):
        builder.package(*inputs)
    assert inputs[1].read_bytes() == b"existing review artifact"


def test_another_build_cannot_use_the_pinned_instructions(inputs):
    metadata = json.loads(inputs[0].read_text())
    metadata["commit"] = "another-build"
    inputs[0].write_text(json.dumps(metadata))
    with pytest.raises(ValueError, match="pinned identity"):
        builder.package(*inputs)
