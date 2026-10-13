import argparse
import datetime as dt
import json

import scripts.run_pipeline as pipeline


def test_write_report_records_command_hardware_stage_and_summary(tmp_path, monkeypatch) -> None:
    monkeypatch.setattr(pipeline, "ROOT", tmp_path)
    checkpoint = tmp_path / "checkpoints" / "01_base"
    checkpoint.mkdir(parents=True)
    (checkpoint / "model.safetensors").write_bytes(b"weights")
    (checkpoint / "stage_manifest.json").write_text(
        json.dumps(
            {
                "stage": "pretraining",
                "dataset": {"path": "data/base/train.txt"},
                "training_arguments": {"block_size": 1024, "learning_rate": 0.0003},
                "training_steps": 3,
                "metrics": {"train_train_runtime": 12.5, "final_eval_loss": 1.25},
            }
        ),
        encoding="utf-8",
    )
    monkeypatch.setattr(pipeline, "STAGE_OUTPUTS", {"base": checkpoint})
    monkeypatch.setattr(
        pipeline,
        "hardware_info",
        lambda: {"cpu": "test CPU", "ram": "8.00 GiB", "gpu": "test GPU"},
    )
    args = argparse.Namespace(stages="base", profile="test", force_data=False, skip_compare=True)

    report = pipeline.write_report(
        launch_time=dt.datetime(2026, 10, 5, 9, 30, 0, tzinfo=dt.timezone.utc),
        elapsed_seconds=15.0,
        args=args,
        stages=[pipeline._load_stage_record("base", 14.0)],
        commands=[{"stage": "base", "argv": ["python", "-m", "src.pretrain", "--device", "auto"]}],
        status="completed",
        error=None,
    )

    text = report.read_text(encoding="utf-8")
    assert report.name == "run_pipeline_2026-10-05_09-30-00.md"
    assert "--no-force-data --skip-compare" in text
    assert "test CPU" in text
    assert "8.00 GiB" in text
    assert "test GPU" in text
    assert "configs/tiny_llama.json" in text
    assert "7.00 B" in text
    assert "train_train_runtime" in text
    assert "Final trained checkpoint" in text
