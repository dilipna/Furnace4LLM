"""Exercise installed code with no developer tools on PATH and real browser/API calls."""

from __future__ import annotations

import argparse
import contextlib
import json
import os
import subprocess
import tempfile
import zipfile
from datetime import UTC, datetime
from pathlib import Path

import httpx
from playwright.sync_api import expect, sync_playwright

ROOT = Path(__file__).resolve().parents[1]


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--app", type=Path, required=True)
    parser.add_argument("--out", type=Path, required=True)
    parser.add_argument("--screenshots", type=Path, required=True)
    parser.add_argument("--browser-executable", type=Path)
    args = parser.parse_args()
    args.app = args.app.resolve()
    args.screenshots.mkdir(parents=True, exist_ok=True)
    workspace = Path(tempfile.mkdtemp(prefix="furnace-installed-smoke-"))
    build = json.loads((args.app / "build.json").read_text())
    record = {
        "schema": "furnace-installed-smoke-v1",
        "recorded_at": datetime.now(UTC).isoformat(),
        "build": build,
        "checks": {},
        "model_inference": False,
        "clean_profile": False,
    }
    checks = record["checks"]
    completed = False
    env = {
        **os.environ,
        "PATH": os.path.join(os.environ.get("SYSTEMROOT", "C:\\Windows"), "System32"),
        "PYTHONHOME": "invalid-test-value",
        "PYTHONPATH": "invalid-test-value",
    }
    child = subprocess.Popen(  # noqa: S603 -- installed interpreter, test-owned probe and workspace
        [
            str(args.app / "runtime/python.exe"),
            "-I",
            str(ROOT / "scripts/installed_probe.py"),
            str(args.app),
            str(workspace),
        ],
        stdin=subprocess.PIPE,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        text=True,
        env=env,
    )
    try:
        assert child.stdout is not None
        ready = json.loads(child.stdout.readline())
        assert ready["url"].startswith("http://127.0.0.1:")
        notice = args.app / "LICENSE"
        checks["project_notice_matches_source"] = (
            notice.is_file() and notice.read_bytes() == (ROOT / "LICENSE").read_bytes()
        )
        assert checks["project_notice_matches_source"], (
            "Installed Furnace license is missing or stale"
        )
        checks["installed_code_with_no_python_uv_git_on_path"] = True
        record["installed_module"] = ready["installed_module"]
        headers = {"x-furnace-session": ready["token"]}

        def api(path: str):
            return httpx.get(
                ready["url"] + "/api/" + path, headers=headers, timeout=30, trust_env=False
            ).json()

        model = workspace / "metadata-project"
        model.mkdir()
        (model / "config.json").write_text('{"model_type":"smoke_metadata_only"}')
        source = "from pathlib import Path\nPath(__file__).with_name('executed').touch()\n"
        (model / "research.py").write_text(source)
        kit = workspace / "cli-kit"
        cli = subprocess.run(  # noqa: S603 -- installed CLI, disposable metadata project
            [
                str(args.app / "runtime/python.exe"),
                "-I",
                "-m",
                "furnace.cli",
                "starter",
                str(model),
                "--output",
                str(kit),
            ],
            env=env,
            capture_output=True,
            text=True,
            timeout=30,
            check=True,
        )
        assessment = json.loads(cli.stdout)
        checks["researcher_cli_kit_export"] = assessment["execution_performed"] is False
        example = json.loads((kit / "evaluation-cases.example.jsonl").read_text(encoding="utf-8"))

        with sync_playwright() as p:
            browser = p.chromium.launch(
                executable_path=str(args.browser_executable) if args.browser_executable else None
            )
            page = browser.new_page(viewport={"width": 1440, "height": 960}, device_scale_factor=1)
            errors = []
            execution_requests = []
            page.on(
                "request",
                lambda request: (
                    execution_requests.append(request.method)
                    if request.method == "POST"
                    and request.url.rsplit("/", 1)[-1]
                    in {"prepare", "start", "run", "evaluate", "predict", "connect"}
                    else None
                ),
            )
            page.on("pageerror", lambda e: errors.append(str(e)))
            page.on(
                "console",
                lambda message: errors.append(message.text) if message.type == "error" else None,
            )
            page.goto(ready["url"] + "/#session=" + ready["token"])
            expect(page.get_by_text("INFRASTRUCTURE FOR YOUR MODEL", exact=True)).to_be_visible()
            checks["researcher_home_opened"] = True
            expect(
                page.get_by_role("heading", name="What would you like to work on?")
            ).to_be_visible()
            try:
                expect(page.locator("#first-run")).to_be_visible(timeout=30000)
            except Exception:
                record["browser_errors"] = [
                    message.replace(ready["token"], "<redacted>") for message in errors
                ]
                page.screenshot(path=str(args.screenshots / "failed-first-run.png"), full_page=True)
                record["diagnostic_system_response"] = httpx.get(
                    ready["url"] + "/api/system", headers=headers, timeout=30, trust_env=False
                ).status_code
                raise
            checks["opened_studio_in_browser"] = True
            system = api("system")
            record["preflight"] = system["runtime"]
            checks["preflight_read_only"] = system["workspace"] == "available"
            page.screenshot(path=str(args.screenshots / "studio-home.png"), full_page=True)
            page.get_by_role("button", name="Open guided example", exact=False).click()
            expect(page.locator("#count")).to_have_text("1 / 2")
            projects = api("projects")
            checks["guided_example_saved"] = len(projects) == 1 and len(projects[0]["cases"]) == 2
            page.screenshot(path=str(args.screenshots / "studio-example.png"), full_page=True)
            with page.expect_download() as exported:
                page.locator("#download").click()
            archive_path = exported.value.path()
            assert archive_path is not None
            with zipfile.ZipFile(archive_path) as archive:
                checks["kit_export"] = bool(archive.namelist())
            checks["kit_export_through_ui"] = True

            # Exercise the researcher's second project using installed code, not
            # a developer import or the guided fixture's case list.
            page.locator("#new-project").click()
            page.locator('#add-form input[name="name"]').fill("Installed researcher project")
            page.locator('#add-form input[name="path"]').fill(str(model))
            page.locator('#add-form button[type="submit"]').click()
            expect(page.locator("#project-title")).to_have_text("Installed researcher project")
            projects = api("projects")
            assert len(projects) == 2
            project = next(p for p in projects if p["name"] == "Installed researcher project")
            pid = project["id"]
            page.locator('[data-view="evaluations"]').click()
            page.locator("#case-import-file").set_input_files(
                kit / "evaluation-cases.example.jsonl"
            )
            expect(page.locator("#case-import-status")).to_contain_text("cases ready for review")
            page.locator("#case-import-save").click()
            expect(page.locator("#notice")).to_contain_text("saved")
            saved = api(f"projects/{pid}")
            assert len(saved["cases"]) == 1
            case = saved["cases"][0]
            assert case["name"] == example["name"] and case["input"] == example["input"]
            assert case["scoring"]["number"] == 180 and case["status"] == "not_run"
            page.locator('[data-view="overview"]').click()
            with page.expect_download() as reexported:
                page.locator("#download").click()
            path = reexported.value.path()
            assert path is not None
            with zipfile.ZipFile(path) as archive:
                assert json.loads(archive.read("evaluation-cases.example.jsonl")) == case
            checks["researcher_kit_round_trip"] = True
            page.locator("#model-workspace-link").click()
            expect(page.locator("#model-project")).to_have_value(pid)
            page.reload(wait_until="networkidle")
            expect(page.locator("#model-project")).to_have_value(pid)
            page.get_by_role("link", name="Back to workspace", exact=False).click()
            expect(page.locator("#project-title")).to_have_text(project["name"])
            checks["researcher_project_handoff"] = True
            saved = api(f"projects/{pid}")
            checks["no_implicit_model_execution"] = (
                saved["evaluation"] is None
                and saved["model_endpoint"]["evaluation"] is None
                and api(f"projects/{pid}/managed")["status"] == "not_configured"
                and not execution_requests
                and not (workspace / "artifacts").exists()
                and not (model / "executed").exists()
                and (model / "research.py").read_text() == source
            )
            page.screenshot(
                path=str(args.screenshots / "researcher-kit-round-trip.png"), full_page=True
            )
            checks["no_browser_errors"] = not errors
            record["browser_errors"] = [
                message.replace(ready["token"], "<redacted>") for message in errors
            ]
            browser.close()
        assert all(checks.values()), record
        completed = True
    finally:
        if child.stdin:
            with contextlib.suppress(OSError):
                child.stdin.write("quit\n")
                child.stdin.flush()
        stdout, stderr = child.communicate(timeout=60)
        checks["quit_and_lease_released"] = (
            child.returncode == 0 and '"lease_released": true' in stdout
        )
        if child.returncode:
            raise RuntimeError("Installed Studio probe failed: " + stderr[-1000:])
        record["completed"] = completed
        record["result"] = "passed" if completed and all(checks.values()) else "failed"
        args.out.parent.mkdir(parents=True, exist_ok=True)
        args.out.write_text(json.dumps(record, indent=2) + "\n", encoding="utf-8")
    assert record["result"] == "passed"
    print(args.out)


if __name__ == "__main__":
    main()
