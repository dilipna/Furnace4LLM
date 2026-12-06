"""Website-only publishing must fail closed around installer bytes."""

import subprocess
import sys
from pathlib import Path


def test_website_only_gate(tmp_path):
    source = Path(__file__).resolve().parents[3] / "scripts/check_pages_bundle.py"
    script = tmp_path / "scripts/check_pages_bundle.py"
    script.parent.mkdir()
    script.write_text(source.read_text())
    export = tmp_path / "apps/web/out"
    export.mkdir(parents=True)
    (export / "index.html").write_text("site")

    def run():
        return subprocess.run([sys.executable, str(script), "--website-only"], capture_output=True)

    assert run().returncode == 0
    (export / "_redirects").write_text("/pricing /pilot#terms-h 302")
    assert run().returncode != 0
    (export / "_redirects").unlink()
    (export / "unapproved.exe").write_bytes(b"installer")
    assert run().returncode != 0
    (export / "unapproved.exe").unlink()
    (export / "downloads").mkdir()
    (export / "downloads/installer.json").write_text("{}")
    assert run().returncode != 0
