"""Assemble the private November pilot handoff; never install, send or publish it."""

import argparse
import hashlib
import json
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PARTICIPANT_FILES = {
    "clean-account-install.txt": "clean-account-install.md",
    "participant-sheet.txt": "participant-sheet.md",
    "sample-document.txt": "sample-document.txt",
    "results.txt": "results.txt",
}


def package(metadata: Path, out: Path, packet: Path, license_file: Path) -> Path:
    identity = json.loads((packet / "installer-identity.json").read_text(encoding="utf-8"))
    info = json.loads(metadata.read_text(encoding="utf-8"))
    name = identity["file"]
    if Path(name).name != name or not name.endswith("-windows-x64.exe"):
        raise ValueError("Unsafe installer filename")
    if info.get("source_dirty") is not False or any(
        info.get(key) != identity[key] for key in ("commit", "file", "sha256")
    ):
        raise ValueError("Installer does not match this pilot's pinned identity")
    binary = (metadata.parent / name).read_bytes()
    if len(binary) != info["bytes"] or hashlib.sha256(binary).hexdigest() != identity["sha256"]:
        raise ValueError("Installer bytes do not match the recorded checksum")
    files = {
        name: binary,
        "installer.json": metadata.read_bytes(),
        "LICENSE.txt": license_file.read_bytes(),
    }
    for filename, source in PARTICIPANT_FILES.items():
        files[filename] = (packet / source).read_bytes()
    checklist = files["clean-account-install.txt"].decode("utf-8")
    if name not in checklist or identity["sha256"] not in checklist:
        raise ValueError("Install instructions refer to another artifact")
    files["START-HERE.txt"] = (
        "FURNACE - PRIVATE PILOT, NOT A PUBLIC RELEASE\n\n"
        "1. Extract the entire ZIP into a new folder. Do not run from inside the ZIP.\n"
        "2. Open participant-sheet.txt in Notepad before implementation notes.\n"
        "3. For installation, follow clean-account-install.txt in a separate test account.\n"
        "4. Record actual observations in results.txt; do not prefill successes.\n\n"
        f"Installer: {name}\nExpected SHA-256: {identity['sha256']}\n"
        f"Source: {identity['commit']}\n\n"
        "The installer is unsigned. Stop on a checksum mismatch or security-policy block;\n"
        "do not disable protection. Downloads/model execution require explicit approval.\n"
        "Use only the supplied synthetic document, never private/customer material.\n\n"
        "This archive includes Furnace's MIT notice alongside the unchanged provisional\n"
        "installer. The final release must include the later embedded-notice correction\n"
        "and repeat both installed journeys on its exact bytes. This packet is not final\n"
        "release acceptance, publication permission or evidence of a human session.\n"
    ).encode()
    files["SHA256SUMS"] = "".join(
        f"{hashlib.sha256(data).hexdigest()}  {filename}\n"
        for filename, data in sorted(files.items())
    ).encode()
    checksum = out.with_suffix(out.suffix + ".sha256")
    if out.exists() or checksum.exists():
        raise FileExistsError("Choose a new output; packets/checksums are not overwritten")
    out.parent.mkdir(parents=True, exist_ok=True)
    with zipfile.ZipFile(out, "x", zipfile.ZIP_DEFLATED) as archive:
        for filename, data in files.items():
            archive.writestr(filename, data)
    with out.open("rb") as handle:
        digest = hashlib.file_digest(handle, "sha256").hexdigest()
    with checksum.open("x", encoding="utf-8", newline="\n") as handle:
        handle.write(f"{digest}  {out.name}\n")
    return out


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--metadata", type=Path, required=True)
    parser.add_argument("--out", type=Path, required=True)
    args = parser.parse_args()
    print(
        package(
            args.metadata, args.out, ROOT / "docs/operations/pilot-2026-11-29", ROOT / "LICENSE"
        )
    )


if __name__ == "__main__":
    main()
