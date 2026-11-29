import io
import json
import mimetypes
import zipfile
from pathlib import Path

import pytest
from fastapi.testclient import TestClient
from furnace_api.studio import create_app

TOKEN = "studio-test-token-" * 3


@pytest.mark.parametrize(
    "name",
    ["studio.js", "model.js", "studio-state.mjs", "case-import.mjs", "studio.css", "favicon.svg"],
)
def test_asset_mime_does_not_depend_on_windows_registry(setup, monkeypatch, name):
    mimetypes.init()
    for extension in (".js", ".mjs", ".css", ".svg"):
        monkeypatch.setitem(mimetypes.types_map, extension, "text/plain")
    client, _, _ = setup
    response = client.get("/assets/" + name)
    expected = (
        "image/svg+xml"
        if name.endswith(".svg")
        else "text/css"
        if name.endswith(".css")
        else "text/javascript"
    )
    assert response.status_code == 200
    assert response.headers["content-type"].startswith(expected)
    assert response.content


@pytest.fixture
def setup(tmp_path):
    model = tmp_path / "model"
    model.mkdir()
    (model / "config.json").write_text('{"model_type":"test_metadata_only"}')
    (model / "research.py").write_text("raise RuntimeError('must never execute')")
    app = create_app(tmp_path / "workspace", TOKEN)
    with TestClient(
        app, base_url="http://localhost", headers={"x-furnace-session": TOKEN}
    ) as client:
        yield client, model, tmp_path


def add(client, model):
    response = client.post("/api/projects", json={"name": "Research model", "path": str(model)})
    assert response.status_code == 201, response.text
    return response.json()


def test_complete_workspace_roundtrip_export_and_removal(setup):
    client, model, _ = setup
    project = add(client, model)
    pid = project["id"]
    assert project["runtime"] == "not_connected"
    assert not project["assessment"]["execution_performed"]
    contract = {
        "architecture": "Experimental recurrent",
        "task": "text_generation",
        "device": "cpu",
    }
    assert client.put(f"/api/projects/{pid}/contract", json=contract).status_code == 200
    plan = {"compute": "customer", "memory_gb": 4, "timeout_seconds": 20, "log_retention_days": 7}
    result = client.put(f"/api/projects/{pid}/plan", json=plan).json()
    assert result["plan"]["billing"] == "inactive"
    assert result["plan"]["provisioning"] == "not_started"
    assert result["plan"]["subscription_usd_month"] == 20
    cases = {
        "cases": [
            {
                "name": "A representative case",
                "input": "sanitized input",
                "expected_behavior": "author supplied expectation",
            }
        ]
    }
    assert (
        client.put(f"/api/projects/{pid}/cases", json=cases).json()["cases"][0]["status"]
        == "not_run"
    )
    # Source can change after assessment; exporting uses the saved snapshot.
    (model / "config.json").write_text("invalid source changed later")
    result = client.post(f"/api/projects/{pid}/kit")
    assert result.status_code == 200
    with zipfile.ZipFile(io.BytesIO(result.content)) as kit:
        assert len(kit.namelist()) == 7
        summary = kit.read("evidence-summary.md").decode()
        assert pid in summary and "No saved attempt" in summary
        assert "not a live health check" in summary
        assert json.loads(kit.read("assessment.json")) == project["assessment"]
        assert (
            json.loads(kit.read("model-contract.json"))["architecture"] == "Experimental recurrent"
        )
        assert json.loads(kit.read("evaluation-cases.example.jsonl"))["status"] == "not_run"
        assert json.loads(kit.read("workspace-plan.json"))["plan"]["compute"] == "customer"
    saved = client.get(f"/api/projects/{pid}").json()
    assert saved["cases"][0]["name"] == "A representative case"
    assert len(saved["events"]) == 4
    assert "sanitized input" not in json.dumps(saved["events"])
    assert client.post(f"/api/projects/{pid}/start").status_code == 409
    assert client.delete(f"/api/projects/{pid}").status_code == 204
    assert (model / "research.py").exists()
    assert client.get("/api/projects").json() == []


def test_metadata_restart_rotates_token_and_preserves_saved_configuration(tmp_path):
    workspace = tmp_path / "workspace"
    with TestClient(
        create_app(workspace, TOKEN),
        base_url="http://localhost",
        headers={"x-furnace-session": TOKEN},
    ) as client:
        project = client.post("/api/examples/framework").json()
        pid = project["id"]
        client.put(f"/api/projects/{pid}/contract", json={"notes": "saved before restart"})
        saved = client.get(f"/api/projects/{pid}").json()
    with TestClient(
        create_app(workspace, TOKEN + "new"),
        base_url="http://localhost",
        headers={"x-furnace-session": TOKEN + "new"},
    ) as other:
        restored = other.get(f"/api/projects/{pid}").json()
        assert restored == saved
        assert restored["contract"]["notes"] == "saved before restart"
        assert other.get("/api/projects", headers={"x-furnace-session": TOKEN}).status_code == 401


@pytest.mark.parametrize(
    "method,path",
    [
        ("get", "/api/projects"),
        ("post", "/api/projects"),
        ("post", "/api/projects/unknown/kit"),
        ("delete", "/api/projects/unknown"),
    ],
)
def test_no_local_files_without_session(setup, method, path):
    client, _, _ = setup
    assert getattr(client, method)(path, headers={"x-furnace-session": "wrong"}).status_code == 401


def test_cross_origin_host_and_payload_guards(setup):
    client, model, _ = setup
    assert (
        client.post(
            "/api/projects",
            headers={"origin": "https://evil.example"},
            json={"name": "x", "path": str(model)},
        ).status_code
        == 403
    )
    assert client.get("/api/projects", headers={"host": "evil.example"}).status_code == 400
    assert client.post("/api/projects", content=b"x" * 65537).status_code == 413
    assert client.post("/api/projects", content=b"{bad").status_code == 422
    assert (
        client.post(
            "/api/projects", json={"name": "x", "path": str(model), "execute": True}
        ).status_code
        == 422
    )
    assert client.get("/assets/missing.txt").status_code == 422
    assert client.get("/").headers["content-security-policy"].startswith("default-src 'self'")
    assert client.get("/").headers["cache-control"] == "no-store"


def test_model_limit_duplicate_missing_and_validation(setup):
    client, model, root = setup
    first = add(client, model)
    assert add(client, model)["id"] == first["id"]
    for name in ["second", "third"]:
        (root / name).mkdir()
    assert (
        client.post(
            "/api/projects", json={"name": "second", "path": str(root / "second")}
        ).status_code
        == 201
    )
    assert (
        client.post(
            "/api/projects", json={"name": "third", "path": str(root / "third")}
        ).status_code
        == 409
    )
    assert len(client.get("/api/projects").json()) == 2
    assert (
        client.post("/api/projects", json={"name": "bad", "path": str(root / "absent")}).status_code
        == 422
    )
    pid = first["id"]
    assert (
        client.put(
            f"/api/projects/{pid}/plan",
            json={
                "compute": "furnace",
                "memory_gb": 0,
                "timeout_seconds": 10,
                "log_retention_days": 7,
            },
        ).status_code
        == 422
    )
    assert (
        client.put(f"/api/projects/{pid}/contract", json={"task": "arbitrary-code"}).status_code
        == 422
    )
    assert (
        client.put(
            f"/api/projects/{pid}/cases",
            json={"cases": [{"name": "x", "input": "", "expected_behavior": "x"}]},
        ).status_code
        == 422
    )
    assert client.get("/api/projects/missing").status_code == 404


def test_startup_and_assets_are_real_local_application(setup):
    client, _, _ = setup
    assert client.get("/healthz").json() == {
        "studio": "ready",
        "managed_servers": {},
        "billing": "inactive",
    }
    assert "INFRASTRUCTURE FOR YOUR MODEL" in client.get("/").text
    assert "Proposed $20/month" in client.get("/").text
    assert "A little help." in client.get("/examples/documents").text
    assert "What would you like to work on?" in client.get("/advanced").text
    assert client.get("/assets/studio.js").status_code == 200
    assert client.get("/assets/studio.css").status_code == 200
    with pytest.raises(ValueError, match="strong"):
        create_app(Path("unused"), "short")


@pytest.mark.parametrize("started", [True, False])
def test_launch_interrupt_has_no_traceback(tmp_path, monkeypatch, started):
    import uvicorn
    from furnace_api import studio

    class InterruptedServer:
        def __init__(self, config):
            self.started = started

        def run(self):
            # Uvicorn can re-raise SIGINT after its lifespan cleanup completes.
            raise KeyboardInterrupt

    monkeypatch.setattr(studio, "create_app", lambda *args: object())
    monkeypatch.setattr(uvicorn, "Server", InterruptedServer)
    try:
        if started:
            studio.launch(tmp_path, 8787, open_browser=False)
        else:
            with pytest.raises(SystemExit) as stopped:
                studio.launch(tmp_path, 8787, open_browser=False)
            assert stopped.value.code == 130
    except KeyboardInterrupt:
        pytest.fail("Normal Ctrl+C escaped the application boundary")


@pytest.mark.parametrize("failure", [None, RuntimeError("unexpected server failure")])
def test_launch_still_reports_server_failure(tmp_path, monkeypatch, failure):
    import uvicorn
    from furnace_api import studio

    class FailedServer:
        started = False

        def __init__(self, config):
            pass

        def run(self):
            if failure:
                raise failure

    monkeypatch.setattr(studio, "create_app", lambda *args: object())
    monkeypatch.setattr(uvicorn, "Server", FailedServer)
    with pytest.raises(
        RuntimeError if failure else SystemExit, match=r"server failure|could not start"
    ):
        studio.launch(tmp_path, 8787, open_browser=False)
