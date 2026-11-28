"""Shared optimizer-step console logging, without running a GPU trainer."""
from types import SimpleNamespace

import pytest

import src.training_utils as utils


def test_progress_includes_timestamp_steps_metrics_eta(monkeypatch, capsys):
    times = iter([10.0, 20.0, 30.0])
    monkeypatch.setattr(utils.time, "perf_counter", lambda: next(times))
    monkeypatch.setattr(utils, "clock_timestamp", lambda: "2026-11-24T15:00:00+01:00")
    cb = utils.TrainingProgressCallback("base")
    args = SimpleNamespace(num_train_epochs=1.0)
    state = SimpleNamespace(global_step=0, max_steps=10, epoch=0.0, is_world_process_zero=True)
    control = object()

    assert cb.on_train_begin(args, state, control) is control
    state.global_step = 2
    state.epoch = 0.2
    assert cb.on_log(args, state, control, logs={"loss": 2.5, "learning_rate": 0.0003}) is control
    state.global_step = 10
    state.epoch = 1.0
    assert cb.on_train_end(args, state, control) is control
    result = capsys.readouterr().out

    assert "[2026-11-24T15:00:00+01:00]" in result
    assert "step 0/10" in result
    assert "step 2/10" in result
    assert "epoch=0.20" in result
    assert "loss=2.5" in result
    assert "lr=0.0003" in result
    assert "elapsed=00:00:10" in result
    assert "ETA=00:00:40" in result
    assert "step 10/10" in result
    assert "training time=00:00:20" in result


def test_missing_metrics_and_rank_behavior(monkeypatch, capsys):
    monkeypatch.setattr(utils.time, "perf_counter", lambda: 1.0)
    monkeypatch.setattr(utils, "clock_timestamp", lambda: "t")
    callback = utils.TrainingProgressCallback("dpo")
    control = object()
    args = SimpleNamespace(num_train_epochs=1.0)
    state = SimpleNamespace(global_step=0, max_steps=5, epoch=0, is_world_process_zero=True)

    callback.on_train_begin(args, state, control)
    capsys.readouterr()
    assert callback.on_log(args, state, control, logs={"eval_loss": 0.5}) is control
    assert capsys.readouterr().out == ""
    state.is_world_process_zero = False
    assert callback.on_log(args, state, control, logs={"loss": 0.5}) is control
    assert capsys.readouterr().out == ""
    state.is_world_process_zero = True
    assert callback.on_log(args, state, control, logs={"loss": 0.5}) is control
    assert "ETA=unknown" in capsys.readouterr().out


@pytest.mark.parametrize("seconds,expected", [
    (0, "00:00:00"), (72, "00:01:12"), (3661.2, "01:01:01"),
])
def test_duration(seconds, expected):
    assert utils.format_duration(seconds) == expected
