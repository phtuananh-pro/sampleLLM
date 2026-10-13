"""Tests for independently loadable, architecture-compatible checkpoint stages."""

from transformers import AutoModelForCausalLM, AutoTokenizer

from src.checkpoint_manifest import read_manifest, tokenizer_identity, validate_lineage
from src.model import architecture_metadata


def test_complete_lineage_is_independently_loadable(complete_smoke_root) -> None:
    paths = [complete_smoke_root / name for name in ("01_base", "02_sft", "03_dpo")]
    validate_lineage(paths)
    manifests = [read_manifest(path) for path in paths]
    assert manifests[0]["stage"] == "pretraining"
    assert manifests[0]["parent_checkpoint"] is None
    assert manifests[1]["stage"] == "sft"
    assert manifests[1]["parent_checkpoint"] == "../01_base"
    assert manifests[2]["stage"] == "dpo"
    assert manifests[2]["parent_checkpoint"] == "../02_sft"

    architectures = []
    tokenizer_fingerprints = []
    for path in paths:
        tokenizer = AutoTokenizer.from_pretrained(path, local_files_only=True)
        model = AutoModelForCausalLM.from_pretrained(path, local_files_only=True)
        architectures.append(architecture_metadata(model.config))
        tokenizer_fingerprints.append(tokenizer_identity(tokenizer)["fingerprint"])
    assert architectures[0] == architectures[1] == architectures[2]
    assert len(set(tokenizer_fingerprints)) == 1


def test_dpo_manifest_makes_reference_policy_explicit(complete_smoke_root) -> None:
    manifest = read_manifest(complete_smoke_root / "03_dpo")
    arguments = manifest["training_arguments"]
    assert arguments["reference_frozen"] is True
    assert arguments["policy_start"] == arguments["reference_start"]
    assert manifest["metrics"]["reference_trainable_parameters"] == 0
