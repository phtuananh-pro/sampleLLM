"""Protect completed stages; explicitly overwrite only selected checkpoint outputs."""
from pathlib import Path

import pytest

from scripts import run_pipeline
from src.train import build_parser as training_parser
from src.training_utils import pending_output, prepare_output, publish_output


def _make_staged(output: Path) -> Path:
    pending = pending_output(output)
    pending.mkdir(parents=True)
    (pending / "stage_manifest.json").write_text("{}", encoding="utf-8")
    (pending / "adapter_model.safetensors").write_text("new adapter", encoding="utf-8")
    return pending


def test_checkpoint_collision_requires_explicit_overwrite(tmp_path):
    dest = tmp_path / "checkpoints" / "03_dpo"
    dest.mkdir(parents=True)
    (dest / "old.txt").write_text("original", encoding="utf-8")
    with pytest.raises(FileExistsError, match="--overwrite-checkpoint"):
        prepare_output(dest)
    prepare_output(dest, overwrite=True)
    assert (dest / "old.txt").read_text(encoding="utf-8") == "original"


def test_overwrite_publishes_new_and_archives_old(tmp_path):
    dest = tmp_path / "checkpoints" / "03_dpo"
    dest.mkdir(parents=True)
    (dest / "stage_manifest.json").write_text('{"stage":"dpo"}', encoding="utf-8")
    (dest / "adapter_model.safetensors").write_text("old adapter", encoding="utf-8")
    staged = _make_staged(dest)
    backup = publish_output(staged, dest, overwrite=True)
    assert backup is not None and backup.is_dir()
    assert (backup / "adapter_model.safetensors").read_text(encoding="utf-8") == "old adapter"
    assert (dest / "adapter_model.safetensors").read_text(encoding="utf-8") == "new adapter"
    assert not staged.exists()


def test_publish_failure_rolls_back_existing_checkpoint(tmp_path, monkeypatch):
    dest = tmp_path / "03_dpo"
    dest.mkdir()
    (dest / "old.txt").write_text("precious", encoding="utf-8")
    staged = _make_staged(dest)
    native_rename = Path.rename

    def fail_pending_rename(path, target):
        if path == staged:
            raise OSError("simulated Windows rename failure")
        return native_rename(path, target)

    monkeypatch.setattr(Path, "rename", fail_pending_rename)
    with pytest.raises(OSError, match="simulated"):
        publish_output(staged, dest, overwrite=True)
    assert (dest / "old.txt").read_text(encoding="utf-8") == "precious"
    assert staged.exists()
    assert not list(tmp_path.glob("03_dpo.backup-*"))


def test_previous_workspace_is_not_removed_even_with_overwrite(tmp_path):
    dest = tmp_path / "03_dpo"
    dest.mkdir()
    trainer = dest.parent / ".trainer-03_dpo"
    trainer.mkdir()
    with pytest.raises(FileExistsError, match="incomplete training workspace"):
        prepare_output(dest, overwrite=True)
    assert trainer.exists() and dest.exists()


def test_stage_output_cannot_be_replaced_by_symlink_or_file(tmp_path):
    dest = tmp_path / "03_dpo"
    dest.write_text("not a checkpoint", encoding="utf-8")
    with pytest.raises(ValueError, match="non-directory"):
        prepare_output(dest, overwrite=True)


def test_pipeline_preflight_checks_all_stages_before_training(tmp_path, monkeypatch):
    for stage, name in (("cpt", "01_cpt"), ("sft", "02_sft"), ("dpo", "03_dpo")):
        monkeypatch.setitem(run_pipeline.STAGE_OUTPUTS, stage, tmp_path / name)
    existing = run_pipeline.STAGE_OUTPUTS["sft"]
    existing.mkdir()
    # The pipeline must detect SFT before starting a long CPT run.
    with pytest.raises(FileExistsError, match="02_sft"):
        run_pipeline.preflight_outputs(("cpt", "sft", "dpo"))
    run_pipeline.preflight_outputs(("sft",), overwrite=True)
    # Existing SFT must not block rerunning DPO only.
    run_pipeline.preflight_outputs(("dpo",), overwrite=False)


def test_flags_have_default_protection_and_explicit_opt_in():
    assert training_parser().parse_args(["--stage", "dpo"]).overwrite_checkpoint is False
    assert training_parser().parse_args(["--stage", "dpo", "--overwrite-checkpoint"]).overwrite_checkpoint is True
    assert run_pipeline.build_parser().parse_args(["--stages", "dpo"]).overwrite_checkpoints is False
    assert run_pipeline.build_parser().parse_args(
        ["--stages", "dpo", "--overwrite-checkpoints"]
    ).overwrite_checkpoints is True
