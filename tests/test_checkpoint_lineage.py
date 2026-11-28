"""Four-stage Qwen/Base/CPT/SFT/DPO artifact invariants (slow models optional)."""
from transformers import AutoTokenizer
from src.checkpoint_manifest import (
    read_manifest, tokenizer_identity, validate_lineage, validate_sft_continuation_checkpoint,
)


def test_complete_lineage_manifest(complete_smoke_root):
    names=("00_pretrained","01_cpt","02_sft","03_dpo")
    paths=[complete_smoke_root/name for name in names]
    validate_lineage(paths)
    stages=[read_manifest(p)["stage"] for p in paths]
    assert stages==["pretrained","cpt","sft","dpo"]
    assert read_manifest(paths[0])["parent_checkpoint"] is None
    for i in range(1,4):
        info=read_manifest(paths[i])
        assert info["parent_checkpoint"] == "../"+names[i-1]
        assert info["base_checkpoint"] == "../00_pretrained"
    assert len({tokenizer_identity(p)["fingerprint"] for p in paths}) == 1


def test_dpo_uses_frozen_sft_reference(complete_smoke_root):
    info=read_manifest(complete_smoke_root/"03_dpo")
    assert info["training_arguments"]["reference_stage"] == "sft"
    assert info["training_arguments"]["reference_frozen"] is True
    assert info["training_arguments"]["reference_adapter_name"] == "ref"
    assert info["metrics"]["reference_trainable_parameters"] == 0


def test_sft_continuation_accepts_only_validated_sft_stage(tmp_path, monkeypatch):
    import src.checkpoint_manifest as manifest
    monkeypatch.setattr(manifest, "validate_checkpoint", lambda path: {"stage": "sft"})
    assert validate_sft_continuation_checkpoint(tmp_path)["stage"] == "sft"
    for stage in ("pretrained", "cpt", "dpo"):
        monkeypatch.setattr(manifest, "validate_checkpoint", lambda path, stage=stage: {"stage": stage})
        import pytest
        with pytest.raises(ValueError, match="requires an SFT checkpoint"):
            validate_sft_continuation_checkpoint(tmp_path)


def test_configure_sft_continuation_requires_sft_stage_and_distinct_output(tmp_path, monkeypatch):
    import src.train as training
    import pytest
    monkeypatch.setattr(training, "require_file", lambda path, purpose: tmp_path / "data.jsonl")
    monkeypatch.setattr(training, "prepare_output", lambda output, overwrite=False: (output, output.parent))
    monkeypatch.setattr(training, "validate_sft_continuation_checkpoint", lambda path: {"stage": "sft"})
    parser = training.build_parser()
    parent, output = tmp_path / "02_sft", tmp_path / "02_sft_run5"
    args = parser.parse_args(["--stage", "sft", "--checkpoint", str(parent), "--output", str(output), "--continue-sft"])
    assert training.configure(args)[0:2] == (parent, output)
    invalid_stage = parser.parse_args(["--stage", "dpo", "--checkpoint", str(parent), "--continue-sft"])
    with pytest.raises(ValueError, match="requires --stage sft"):
        training.configure(invalid_stage)
    implicit = parser.parse_args(["--stage", "sft", "--continue-sft"])
    with pytest.raises(ValueError, match="explicit --checkpoint"):
        training.configure(implicit)
    same_output = parser.parse_args(["--stage", "sft", "--checkpoint", str(parent), "--output", str(parent), "--continue-sft"])
    with pytest.raises(ValueError, match="separate"):
        training.configure(same_output)


def test_continuation_loads_trainable_adapter_and_remains_valid_sft_parent(tmp_path, monkeypatch):
    import src.model as model_module
    import src.checkpoint_manifest as manifest_module
    import pytest

    parent = tmp_path / "run4_sft"
    parent.mkdir()
    (parent / "adapter_config.json").write_text("{}", encoding="utf-8")
    base = tmp_path / "base"
    calls = {}

    class FakeModel:
        def requires_grad_(self, value):
            calls["frozen"] = not value
            return self

    class FakeAutoModel:
        @classmethod
        def from_pretrained(cls, path, **kwargs):
            calls["base"] = path
            return FakeModel()

    class FakePeftModel:
        @classmethod
        def from_pretrained(cls, model, path, *, is_trainable, local_files_only):
            calls["adapter_path"] = path
            calls["is_trainable"] = is_trainable
            return model

    monkeypatch.setattr(model_module, "AutoModelForCausalLM", FakeAutoModel)
    monkeypatch.setattr(model_module, "PeftModel", FakePeftModel)
    monkeypatch.setattr(model_module, "base_checkpoint_for", lambda path: base)
    monkeypatch.setattr(manifest_module, "read_manifest", lambda path: {"stage": "sft"})
    loaded = model_module.load_checkpoint(parent, trainable=True)
    assert isinstance(loaded, FakeModel)
    assert calls == {"base": base, "adapter_path": parent.resolve(), "is_trainable": True}
    monkeypatch.setattr(manifest_module, "validate_checkpoint", lambda path: {"stage": "sft"})
    assert manifest_module.validate_input_checkpoint(parent, "sft")["stage"] == "sft"
