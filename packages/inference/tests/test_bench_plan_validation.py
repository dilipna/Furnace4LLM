"""Reject mislabeled or empty experiments before any endpoint receives traffic."""

import pytest
from pydantic import ValidationError

from furnace_bench.cli import main
from furnace_bench.schema import ArrivalMode, BenchPlan


@pytest.mark.parametrize(
    "values",
    [
        {"concurrency_levels": []},
        {"concurrency_levels": [0]},
        {"concurrency_levels": [-1]},
        {"concurrency_levels": [0.5]},
        {"concurrency_levels": [float("nan")]},
        {"concurrency_levels": [float("inf")]},
        {"requests_per_level": 0},
        {"repeats": 0},
        {"warmup_requests": -1},
        {"cooldown_s": -1},
        {"telemetry_interval_s": 0},
        {"telemetry_interval_s": float("nan")},
        {"ttft_timeout_s": 0},
        {"total_timeout_s": float("inf")},
    ],
)
def test_invalid_measurement_plans_are_refused(values):
    with pytest.raises(ValidationError):
        BenchPlan(**values)


def test_open_loop_fractional_rates_remain_valid():
    assert BenchPlan(
        arrival=ArrivalMode.poisson, concurrency_levels=[0.5, 1.5]
    ).concurrency_levels == [0.5, 1.5]


def test_cli_rejects_fractional_concurrency_before_running_or_writing(
    monkeypatch, tmp_path, capsys
):
    async def unexpected_run(*args, **kwargs):
        raise AssertionError("invalid configuration reached the runner")

    monkeypatch.setattr("furnace_bench.runner.run_benchmark", unexpected_run)
    output = tmp_path / "results"
    assert (
        main(
            [
                "run",
                "--base-url",
                "http://127.0.0.1:9/v1",
                "--model",
                "unused",
                "--levels",
                "0.5",
                "--out",
                str(output),
            ]
        )
        == 2
    )
    assert not output.exists()
    assert "Invalid benchmark configuration" in capsys.readouterr().err
