"""Read-only gate before an approved Pages deploy: never upload a >25 MiB binary."""

import argparse
import json
from pathlib import Path

root = Path(__file__).resolve().parents[1] / "apps/web/out"
parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument(
    "--website-only",
    action="store_true",
    help="Require an export with no installer metadata or binaries",
)
args = parser.parse_args()
metadata_path = root / "downloads/installer.json"
if args.website_only:
    if metadata_path.exists() or any(root.rglob("*.exe")) or any(root.rglob("*.msi")):
        raise SystemExit("Website-only deployment must not publish an installer or its metadata.")
else:
    metadata = json.loads(metadata_path.read_text())
    if not metadata.get("published") or not metadata.get("download_url", "").startswith(
        "https://github.com/dilipna/Furnace4LLM/releases/download/"
    ):
        raise SystemExit("Stage the approved public release link before a Pages deploy.")
redirects = root / "_redirects"
if redirects.exists():
    for line in redirects.read_text().splitlines():
        fields = line.split()
        if fields and fields[0] == "/pricing":
            raise SystemExit("The current pricing page must not redirect to the legacy pilot.")

oversized = [
    str(p.relative_to(root))
    for p in root.rglob("*")
    if p.is_file() and p.stat().st_size > 25 * 1024 * 1024
]
if oversized:
    raise SystemExit("Pages file-size limit exceeded: " + ", ".join(oversized))
print(
    "Website-only bundle fits Pages limits. No installer published."
    if args.website_only
    else "Public-link bundle fits Pages limits. No deploy performed."
)
