"""Stage reports require neither a GPU nor a model."""
from datetime import datetime, timezone
from types import SimpleNamespace
from contextlib import contextmanager

import pytest

from src.training_report import (
    MIB, read_cuda_peaks, stage_report_path, start_cuda_peaks, write_stage_report,
)


class FakeCuda:
    def __init__(self):
        self.resets = []
        self.contexts = []

    def device_count(self):
        return 1

    def reset_peak_memory_stats(self, index):
        assert index == "cuda:0"
        self.resets.append(index)

    def get_device_name(self, index):
        assert index == "cuda:0"
        return "Test GPU"

    def get_device_properties(self, index):
        assert index == "cuda:0"
        return SimpleNamespace(total_memory=12288 * MIB)

    def max_memory_allocated(self, index):
        assert index == "cuda:0"
        return 6144 * MIB

    def max_memory_reserved(self, index):
        assert index == "cuda:0"
        return 8192 * MIB

    @contextmanager
    def device(self, device):
        assert device == "cuda:0"
        self.contexts.append(device)
        yield


def test_gpu_peaks_are_measured_in_bytes():
    cuda = FakeCuda()
    tracking = start_cuda_peaks(cuda, True)
    assert cuda.resets == ["cuda:0"]
    memory = read_cuda_peaks(cuda, tracking)
    assert memory["status"] == "measured"
    assert cuda.contexts == ["cuda:0", "cuda:0"]
    assert memory["devices"][0]["peak_allocated_bytes"] == 6144 * MIB
    assert memory["devices"][0]["peak_reserved_bytes"] == 8192 * MIB


def test_cpu_never_queries_cuda():
    tracking = start_cuda_peaks(None, False)
    assert read_cuda_peaks(None, tracking) == {"status": "not applicable (CPU)", "devices": []}


def test_cuda_measurement_error_is_not_reported_as_zero():
    class Broken(FakeCuda):
        def reset_peak_memory_stats(self, index):
            raise RuntimeError("unavailable")
    cuda = Broken()
    result = read_cuda_peaks(cuda, start_cuda_peaks(cuda, True))
    assert result["status"] == "unavailable"
    assert "peak_allocated_bytes" not in result["devices"][0]
    assert "unavailable" in result["devices"][0]["error"]


@pytest.mark.parametrize("stage", ["cpt", "sft", "dpo"])
def test_timestamped_report_and_console(tmp_path, capsys, stage):
    started = datetime(2026, 11, 25, 18, 30, 0, 123456, tzinfo=timezone.utc)
    path = stage_report_path(stage, started, tmp_path)
    cuda = FakeCuda()
    manifest = {
        "stage": stage, "training_steps": 155, "training_examples": 1240,
        "validation_examples": 85, "parent_checkpoint": "../01_cpt",
        "metrics": {"train_train_loss": 0.9, "initial_eval_loss": 4.0,
                    "final_eval_loss": 2.0, "train_train_runtime": 120,
                    "gpu_memory": read_cuda_peaks(cuda, start_cuda_peaks(cuda, True)),
                    "epoch_evaluations": [{"epoch": 1, "step": 155, "eval_loss": 2.0}],
                    "last_train_log": {"loss": 0.8, "grad_norm": 2.0}},
        "training_arguments": {"learning_rate": 5e-5, "epochs": 10},
        "dataset": {"path": "data/sft/train.jsonl"},
        "validation_dataset": {"path": "data/sft/validation.jsonl"},
        "model": {"model_type": "qwen3"},
    }
    kwargs = dict(started=started, finished=started, elapsed_seconds=135,
                  manifest=manifest, output=tmp_path / "checkpoint", backup=None,
                  cli_arguments={"device": "cuda", "epochs": 10},
                  hardware={"Python": "test"})
    assert write_stage_report(path, **kwargs) == path
    content = path.read_text(encoding="utf-8")
    assert content in capsys.readouterr().out
    assert path.name == f"train_{stage}_2026-11-25_18-30-00_123456.md"
    assert f"# sampleLLM {stage.upper()} training report" in content
    assert "00:02:15" in content and "00:02:00" in content
    assert "+50.00%" in content and "6144.00" in content and "8192.00" in content
    assert "Per-epoch validation" in content and "5e-05" in content
    with pytest.raises(FileExistsError):
        write_stage_report(path, **kwargs)
