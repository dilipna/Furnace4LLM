"""Failed Docker inspection cannot establish that an owned resource is absent."""

import os
import subprocess
import sys
import threading
import time

import pytest
from furnace.runtime import cleanup as cleanup_module
from furnace.runtime import serving
from furnace.runtime.serving import ServingFault, Supervisor

PYTHON = getattr(sys, "_base_executable", sys.executable)


@pytest.mark.parametrize("linked", ["store", "blobs", "partial", "quarantine"])
def test_linked_weights_store_is_retained_before_any_docker_cleanup(tmp_path, monkeypatch, linked):
    store = tmp_path / "artifacts"
    external = tmp_path / "external"
    external.mkdir()
    (external / "blobs").mkdir()
    sentinel = external / "blobs/keep"
    sentinel.write_bytes(b"external weights must remain")
    if linked != "store":
        store.mkdir()
    link = store if linked == "store" else store / linked
    if sys.platform == "win32":
        import _winapi

        _winapi.CreateJunction(str(external), str(link))
    else:
        link.symlink_to(external, target_is_directory=True)

    def forbidden(*args, **kwargs):
        pytest.fail("Linked stores must be refused before Docker resources are removed")

    monkeypatch.setattr(Supervisor, "_docker", forbidden)
    with pytest.raises(RuntimeError, match="Linked weights store"):
        cleanup_module.cleanup(tmp_path, artifacts=store, dry_run=False)
    assert sentinel.read_bytes() == b"external weights must remain"
    assert link.is_symlink() or link.is_junction()
    assert (
        cleanup_module.main(["--workspace", str(tmp_path), "--artifacts", str(store), "--yes"]) == 1
    )
    assert sentinel.read_bytes() == b"external weights must remain"


def test_unlinked_weights_store_still_removes_only_selected_parts(tmp_path, monkeypatch):
    store = tmp_path / "artifacts"
    (store / "blobs").mkdir(parents=True)
    (store / "blobs/weights").write_bytes(b"selected weights")
    (store / "export.zip").write_bytes(b"keep export")
    monkeypatch.setattr(
        Supervisor,
        "_docker",
        lambda *args, **kwargs: subprocess.CompletedProcess(args, 0, "", ""),
    )
    cleanup_module.cleanup(tmp_path, artifacts=store, dry_run=False)
    assert not (store / "blobs").exists()
    assert (store / "export.zip").read_bytes() == b"keep export"


@pytest.mark.parametrize("phase", ["inspection", "recovery"])
@pytest.mark.parametrize("images", [False, True])
def test_failed_docker_cleanup_keeps_actual_weights_and_skips_images(
    tmp_path, monkeypatch, phase, images
):
    store = tmp_path / "artifacts"
    blob = store / "blobs/sha256/weights"
    blob.parent.mkdir(parents=True)
    blob.write_bytes(b"keep verified weights")
    image_checks = []

    def docker(*args, **kwargs):
        if phase == "inspection":
            raise ServingFault("docker_unavailable")
        return subprocess.CompletedProcess(args, 0, "", "")

    def recover(*args):
        raise ServingFault("cleanup_unconfirmed")

    monkeypatch.setattr(Supervisor, "_docker", docker)
    monkeypatch.setattr(Supervisor, "recover", recover)
    monkeypatch.setattr(
        Supervisor, "image_present", lambda self, image: image_checks.append(image) or False
    )
    report = cleanup_module.cleanup(tmp_path, store, images=images, dry_run=False)
    assert report["docker"] == (
        "docker_unavailable" if phase == "inspection" else "cleanup_unconfirmed"
    )
    assert blob.read_bytes() == b"keep verified weights"
    assert image_checks == []
    assert "artifacts" not in report and "images" not in report


@pytest.mark.parametrize("execute", [False, True], ids=["dry-run", "execute"])
def test_cleanup_cli_reports_docker_failure(tmp_path, monkeypatch, capsys, execute):
    def unavailable(*args, **kwargs):
        raise ServingFault("docker_unavailable")

    monkeypatch.setattr(Supervisor, "_docker", unavailable)
    args = ["--workspace", str(tmp_path)] + (["--yes"] if execute else [])
    assert cleanup_module.main(args) == 1
    assert '"docker": "docker_unavailable"' in capsys.readouterr().out


def test_cleanup_cli_reports_success_after_confirmed_removal(tmp_path, monkeypatch, capsys):
    monkeypatch.setattr(
        Supervisor,
        "_docker",
        lambda *args, **kwargs: subprocess.CompletedProcess(args, 0, "", ""),
    )
    assert cleanup_module.main(["--workspace", str(tmp_path), "--yes"]) == 0
    assert '"dry_run": false' in capsys.readouterr().out


def test_cleanup_cli_reports_pinned_image_removal_failure(tmp_path, monkeypatch, capsys):
    def docker(*args, **kwargs):
        failed = args[1:3] == ("image", "rm")
        return subprocess.CompletedProcess(args, int(failed), "", "image in use" if failed else "")

    monkeypatch.setattr(Supervisor, "_docker", docker)
    monkeypatch.setattr(Supervisor, "image_present", lambda *args: True)
    assert cleanup_module.main(["--workspace", str(tmp_path), "--images", "--yes"]) == 1
    assert '"status": "in_use_or_failed"' in capsys.readouterr().out


def test_actual_cli_without_docker_preserves_weights_and_returns_failure(tmp_path):
    store = tmp_path / "artifacts"
    blob = store / "blobs/sha256/weights"
    blob.parent.mkdir(parents=True)
    blob.write_bytes(b"keep verified weights")
    result = subprocess.run(
        [
            sys.executable,
            "-m",
            "furnace.cli",
            "studio-cleanup",
            "--workspace",
            str(tmp_path),
            "--artifacts",
            str(store),
            "--images",
            "--yes",
        ],
        env={**os.environ, "PATH": ""},
        capture_output=True,
        text=True,
        timeout=20,
        check=False,
    )
    assert result.returncode == 1, (result.stdout, result.stderr)
    assert '"docker": "docker_unavailable"' in result.stdout
    assert blob.read_bytes() == b"keep verified weights"


@pytest.mark.parametrize("kind", ["container", "network"])
def test_unavailable_inspection_is_not_successful_cleanup(tmp_path, monkeypatch, kind):
    supervisor = Supervisor(tmp_path, lambda: {})
    monkeypatch.setattr(
        supervisor,
        "_docker",
        lambda *args, **kwargs: subprocess.CompletedProcess(
            args, 1, "", "Cannot connect to daemon"
        ),
    )
    with pytest.raises(ServingFault):
        supervisor._remove_owned(kind, "owned-resource", "a" * 32)


@pytest.mark.parametrize("kind", ["container", "network", "object"])
def test_missing_resource_is_confirmed_absent(tmp_path, monkeypatch, kind):
    supervisor = Supervisor(tmp_path, lambda: {})
    monkeypatch.setattr(
        supervisor,
        "_docker",
        lambda *args, **kwargs: subprocess.CompletedProcess(
            args, 1, "", f"Error: No such {kind}: test"
        ),
    )
    supervisor._remove_owned("container" if kind == "object" else kind, "test", "a" * 32)


@pytest.mark.parametrize("reported_name", ["test", "another-network"])
def test_daemon_network_not_found_requires_matching_name(tmp_path, monkeypatch, reported_name):
    supervisor = Supervisor(tmp_path, lambda: {})
    monkeypatch.setattr(
        supervisor,
        "_docker",
        lambda *args, **kwargs: subprocess.CompletedProcess(
            args, 1, "", f"Error response from daemon: network {reported_name} not found"
        ),
    )
    if reported_name == "test":
        supervisor._remove_owned("network", "test", "a" * 32)
    else:
        with pytest.raises(ServingFault, match="cleanup_unconfirmed"):
            supervisor._remove_owned("network", "test", "a" * 32)


def test_cancelling_cli_reaps_the_actual_child(tmp_path, monkeypatch):
    processes, errors = [], []
    original = subprocess.Popen

    def capture(*args, **kwargs):
        process = original(*args, **kwargs)
        processes.append(process)
        return process

    monkeypatch.setattr(serving.subprocess, "Popen", capture)
    cancel = threading.Event()
    started = tmp_path / "started"
    command = [
        PYTHON,
        "-c",
        "import pathlib,sys,time; pathlib.Path(sys.argv[1]).write_text('started'); time.sleep(60)",
        str(started),
    ]

    def run():
        try:
            serving._run_cancellable(command, os.environ.copy(), 30, cancel)
        except ServingFault as exc:
            errors.append(exc.code)

    thread = threading.Thread(target=run, daemon=True)
    thread.start()
    try:
        deadline = time.monotonic() + 5
        # write_text creates the file before writing it: wait for the content itself.
        while time.monotonic() < deadline:
            if started.exists() and started.read_text() == "started":
                break
            time.sleep(0.01)
        assert started.read_text() == "started"
    finally:
        cancel.set()
        thread.join(timeout=5)
    assert not thread.is_alive() and errors == ["preparation_cancelled"]
    assert len(processes) == 1 and processes[0].poll() is not None


def test_cli_timeout_reaps_the_actual_child(monkeypatch):
    processes = []
    original = subprocess.Popen

    def capture(*args, **kwargs):
        process = original(*args, **kwargs)
        processes.append(process)
        return process

    monkeypatch.setattr(serving.subprocess, "Popen", capture)
    with pytest.raises(ServingFault, match="docker_timeout"):
        serving._run_cancellable(
            [PYTHON, "-c", "import time; time.sleep(60)"],
            os.environ.copy(),
            0.1,
            threading.Event(),
        )
    assert len(processes) == 1 and processes[0].poll() is not None
