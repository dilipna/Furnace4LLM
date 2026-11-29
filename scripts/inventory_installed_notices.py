"""Inventory installed notice files for review, without loading models or package code."""

import argparse
import hashlib
import importlib.metadata
import json
import sys
import zipfile
from datetime import UTC, datetime
from pathlib import Path


def notice_name(path: Path) -> bool:
    return path.name.lower().startswith(
        ("license", "licence", "notice", "copying", "copyright")
    ) and path.suffix.lower() not in {".py", ".pyc", ".pyd", ".dll"}


def collect(app: Path):
    app = app.resolve()
    site = app / "runtime/Lib/site-packages"
    blobs = {}

    def keep(path):
        path = path.resolve()
        if not path.is_relative_to(app):
            raise ValueError("Notice reference is outside the application")
        name = path.relative_to(app).as_posix()
        if path.is_file():
            blobs[name] = path.read_bytes()
            return name
        return None

    packages = []
    for distribution in importlib.metadata.distributions(path=[str(site)]):
        metadata = distribution.metadata
        notices = []
        for file in distribution.files or []:
            if notice_name(Path(str(file))):
                name = keep(Path(str(distribution.locate_file(file))))
                if name:
                    notices.append(name)
        packages.append(
            {
                "name": metadata.get("Name"),
                "version": distribution.version,
                "license_expression": metadata.get("License-Expression"),
                "license_field": metadata.get("License"),
                "declared_license_files": metadata.get_all("License-File", []),
                "record_available": distribution.files is not None,
                "notice_files": sorted(set(notices)),
            }
        )
    # Runtime/base/Tcl notices are outside the installed Python distributions.
    for path in app.rglob("*"):
        if not path.is_relative_to(site) and path.is_file() and notice_name(path):
            keep(path)
    archives = []
    for path in (app / "runtime").rglob("*"):
        if path.is_file() and path.suffix.lower() in {".whl", ".zip"}:
            if not path.resolve().is_relative_to(app):
                raise ValueError("Embedded archive is outside the application")
            with path.open("rb") as handle:
                digest = hashlib.file_digest(handle, "sha256").hexdigest()
            archives.append(
                {
                    "file": path.relative_to(app).as_posix(),
                    "sha256": digest,
                    "bytes": path.stat().st_size,
                }
            )
    return {
        "packages": sorted(packages, key=lambda row: str(row["name"]).lower()),
        "notices": [
            {"file": name, "sha256": hashlib.sha256(data).hexdigest(), "bytes": len(data)}
            for name, data in sorted(blobs.items())
        ],
        "embedded_archives": archives,
    }, blobs


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--app", type=Path, required=True)
    parser.add_argument("--metadata", type=Path, required=True)
    parser.add_argument("--out", type=Path, required=True)
    args = parser.parse_args()
    app = args.app.resolve()
    if not Path(sys.executable).resolve().is_relative_to(app):
        raise SystemExit("Run this with the installed runtime/python.exe -I")
    if args.out.exists():
        raise SystemExit("Choose a new output directory; inventory records are not overwritten")
    info = json.loads(args.metadata.read_text(encoding="utf-8"))
    build = json.loads((app / "build.json").read_text(encoding="utf-8"))
    for field in ("commit", "built_at", "version", "wheel_sha256"):
        if build[field] != info[field]:
            raise SystemExit("Installed build does not match installer metadata")
    binary = args.metadata.parent / info["file"]
    if binary.name != info["file"]:
        raise SystemExit("Invalid installer filename")
    with binary.open("rb") as handle:
        digest = hashlib.file_digest(handle, "sha256").hexdigest()
    if digest != info["sha256"] or binary.stat().st_size != info["bytes"]:
        raise SystemExit("Installer integrity mismatch")
    record, blobs = collect(app)
    record.update(
        schema="furnace-installed-notice-inventory-v1",
        recorded_at=datetime.now(UTC).isoformat(),
        installed_build=build,
        installer_sha256=digest,
        installed_interpreter=True,
        model_inference=False,
        legal_approval=False,
        scope="Loose notice files and installed package metadata only; embedded archives are listed, not expanded. Not a complete redistribution/legal review.",
    )
    args.out.mkdir(parents=True)
    with zipfile.ZipFile(args.out / "notice-texts.zip", "x", zipfile.ZIP_DEFLATED) as archive:
        for name, data in sorted(blobs.items()):
            archive.writestr(name, data)
    (args.out / "inventory.json").write_text(
        json.dumps(record, indent=2) + "\n", encoding="utf-8", newline="\n"
    )
    print(
        f"Recorded {len(record['packages'])} distributions and {len(blobs)} notice files; no legal approval or model inference"
    )


if __name__ == "__main__":
    main()
