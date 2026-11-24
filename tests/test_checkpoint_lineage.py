"""Four-stage Qwen/Base/CPT/SFT/DPO artifact invariants (slow models optional)."""
from transformers import AutoTokenizer
from src.checkpoint_manifest import read_manifest, tokenizer_identity, validate_lineage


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
    assert info["training_arguments"]["reference_adapter_name"] == "reference"
    assert info["metrics"]["reference_trainable_parameters"] == 0
