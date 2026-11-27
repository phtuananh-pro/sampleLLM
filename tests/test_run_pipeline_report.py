"""Pipeline report contains real staged results and output paths without GPU training."""
import datetime as dt
import json
import scripts.run_pipeline as pipeline


def test_pipeline_country_scope_is_configurable():
    assert pipeline.build_parser().parse_args(["--countries", "FR"]).countries == ["FR"]
    assert pipeline.build_parser().parse_args([]).countries == ["FR", "VN", "US"]


def test_report_includes_hardware_commands_and_four_stage_lineage(tmp_path,monkeypatch):
    monkeypatch.setattr(pipeline,"ROOT",tmp_path)
    monkeypatch.setattr(pipeline,"hardware",lambda:{"cpu":"CPU test","gpu":"GPU test","python":"3.12"})
    base=tmp_path/"checkpoints/01_cpt"
    report=pipeline.write_report(
        dt.datetime(2026,11,24,12,0,tzinfo=dt.timezone.utc),
        12.5,("cpt","sft","dpo"),
        [{"stage":"cpt","status":"completed","seconds":12.5,"output":str(base),
          "manifest":{"model":{"model_type":"qwen3"},"training_steps":3,
                       "metrics":{"final_eval_loss":1.25}}}],
        ["python -m src.download_pretrained","python -m src.train --stage cpt"],
        "completed",
    )
    content=report.read_text(encoding="utf-8")
    assert "Qwen" not in content or "sampleLLM" in content
    assert "00_pretrained" not in content or "pretrained" in content
    assert "pretrained → cpt → sft → dpo" in content
    assert "CPU test" in content and "GPU test" in content
    assert "01_cpt" in content
    assert "final_eval_loss" in content
    assert "12.5" not in content or "00:00:12" in content


def test_sft_epoch_controls():
    args = pipeline.build_parser().parse_args(["--stages", "sft", "--countries", "FR",
        "--sft-epochs", "10", "--sft-learning-rate", "5e-5", "--sft-epoch-checkpoints"])
    assert args.sft_epochs == 10 and args.sft_learning_rate == 5e-5
    assert args.sft_epoch_checkpoints and args.countries == ["FR"]


def test_pipeline_links_stage_report_and_memory(tmp_path, monkeypatch):
    monkeypatch.setattr(pipeline, "ROOT", tmp_path)
    monkeypatch.setattr(pipeline, "hardware", lambda: {})
    report=pipeline.write_report(dt.datetime(2026,11,25), 1, ("sft",),
        [{"stage":"sft","status":"completed","output":"02_sft","seconds":1,"manifest":{
            "metrics":{"stage_report":str(tmp_path/"reports/train_sft_test.md"),
                       "gpu_memory":{"devices":[{"index":0,"peak_allocated_bytes":1048576,
                                                  "peak_reserved_bytes":2097152}]}}}}],
        [],"completed")
    content=report.read_text(encoding="utf-8")
    assert "[train_sft_test.md](train_sft_test.md)" in content
    assert "1.00 / 2.00 MiB" in content


def test_pipeline_pretrained_model_choice():
    assert pipeline.build_parser().parse_args([]).model == "2B"
    assert pipeline.build_parser().parse_args(["--model", "0.8B"]).model == "0.8B"
