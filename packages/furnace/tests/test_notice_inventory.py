import hashlib
import importlib.util
from pathlib import Path

import pytest

spec = importlib.util.spec_from_file_location(
    "notice_inventory",
    Path(__file__).resolve().parents[3] / "scripts/inventory_installed_notices.py",
)
assert spec and spec.loader
module = importlib.util.module_from_spec(spec)
spec.loader.exec_module(module)


def test_notice_bytes_and_packages_without_notices_are_both_recorded(tmp_path):
    site = tmp_path / "runtime/Lib/site-packages"
    for name in ["with_notice", "without_notice"]:
        dist = site / f"{name}-1.0.dist-info"
        dist.mkdir(parents=True)
        (dist / "METADATA").write_text(
            f"Metadata-Version: 2.4\nName: {name}\nVersion: 1.0\nLicense-Expression: MIT\n"
        )
        (dist / "RECORD").write_text(f"{dist.name}/METADATA,,\n")
    dist = site / "with_notice-1.0.dist-info"
    (dist / "LICENSE").write_bytes(b"original notice\r\n")
    with (dist / "RECORD").open("a") as handle:
        handle.write(f"{dist.name}/LICENSE,,\n")
    (tmp_path / "LICENSE").write_bytes(b"project notice")
    record, blobs = module.collect(tmp_path)
    assert len(record["packages"]) == 2
    assert record["packages"][1]["name"] == "without_notice"
    assert record["packages"][1]["notice_files"] == []
    name = "runtime/Lib/site-packages/with_notice-1.0.dist-info/LICENSE"
    assert blobs[name] == b"original notice\r\n"
    assert (
        next(r for r in record["notices"] if r["file"] == name)["sha256"]
        == hashlib.sha256(blobs[name]).hexdigest()
    )


def test_outside_application_notice_reference_is_refused(tmp_path):
    app = tmp_path / "app"
    dist = app / "runtime/Lib/site-packages/example-1.0.dist-info"
    dist.mkdir(parents=True)
    (tmp_path / "LICENSE").write_text("outside content")
    (dist / "METADATA").write_text("Name: example\nVersion: 1.0\n")
    (dist / "RECORD").write_text("../../../../LICENSE,,\n")
    with pytest.raises(ValueError, match="outside"):
        module.collect(app)
