"""Write and validate human-readable checkpoint lineage manifests.

The manifest is deliberately stored beside model weights.  A reader can learn
where a checkpoint came from without opening training code or relying on an
external experiment tracker.
"""

from __future__ import annotations

import hashlib
import importlib.metadata
import json
import os
from pathlib import Path
from typing import Any

from transformers import AutoTokenizer

from .model import architecture_metadata

MANIFEST_NAME = "stage_manifest.json"
LINEAGE = {"pretrained": None, "cpt": "pretrained", "sft": "cpt", "dpo": "sft"}


# Recursively convert paths, collections and training configuration/metric values into JSON-serializable representations.
def _json_safe(value: Any) -> Any:
    """Convert Trainer metrics/config values into portable JSON primitives."""

    if value is None or isinstance(value, (str, int, float, bool)):
        return value
    if isinstance(value, Path):
        return str(value)
    if isinstance(value, dict):
        return {str(key): _json_safe(item) for key, item in value.items()}
    if isinstance(value, (list, tuple)):
        return [_json_safe(item) for item in value]
    if hasattr(value, "item"):
        return value.item()
    return str(value)


# FMg V.9 (artifact integrity): stream the file bytes into SHA-256 without retaining the whole file in memory.
def _sha256_file(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for block in iter(lambda: handle.read(1024 * 1024), b""):
            digest.update(block)
    return digest.hexdigest()


# FMg V.2, V.5: identify prepared training inputs using path and available content/manifest hashes.
def dataset_provenance(dataset: str | Path) -> dict[str, Any]:
    """Record a cheap, stable identity for the prepared training input."""

    path = Path(dataset)
    result: dict[str, Any] = {"path": path.as_posix()}
    if path.is_file():
        result["input_sha256"] = _sha256_file(path)
        manifest = path.parent / "dataset_manifest.json"
        if manifest.is_file():
            result["manifest_sha256"] = _sha256_file(manifest)
            meta = json.loads(manifest.read_text(encoding="utf-8"))
            for key in ("countries", "world_manifest_sha256"):
                if key in meta:
                    result[key] = meta[key]
    return result


# FMg V.9: record installed library versions relevant to interpreting and loading an artifact.
def library_versions() -> dict[str, str]:
    """Record the small set of libraries that defines checkpoint compatibility."""

    names = [
        "torch",
        "peft",
        "transformers",
        "datasets",
        "tokenizers",
        "trl",
        "accelerate",
        "safetensors",
        "huggingface_hub",
    ]
    versions: dict[str, str] = {}
    for name in names:
        try:
            versions[name] = importlib.metadata.version(name)
        except importlib.metadata.PackageNotFoundError:
            versions[name] = "not-installed"
    return versions


# FMg V.5, V.9: fingerprint token IDs, special-token configuration and chat syntax so identical tokenizers can be recognized across separate checkpoint directories.
def tokenizer_identity(tokenizer_or_path: Any) -> dict[str, Any]:
    """Build a stable identity from token IDs, special tokens, and chat syntax.

    Hashing semantic tokenizer state instead of filesystem paths lets identical
    tokenizer copies in 01_base, 02_sft, and 03_dpo compare equal.
    """

    tokenizer = (
        AutoTokenizer.from_pretrained(tokenizer_or_path, local_files_only=True)
        if isinstance(tokenizer_or_path, (str, Path))
        else tokenizer_or_path
    )
    payload = {
        "vocab": sorted(tokenizer.get_vocab().items()),
        "special_tokens_map": tokenizer.special_tokens_map,
        "chat_template": tokenizer.chat_template,
    }
    encoded = json.dumps(payload, ensure_ascii=False, sort_keys=True).encode("utf-8")
    return {
        "class": tokenizer.__class__.__name__,
        "vocab_size": len(tokenizer),
        "fingerprint": hashlib.sha256(encoded).hexdigest(),
        "special_tokens": tokenizer.special_tokens_map,
        "chat_template_sha256": hashlib.sha256(
            (tokenizer.chat_template or "").encode("utf-8")
        ).hexdigest(),
    }


# Read the stage metadata that identifies a checkpoint's learned state and dependencies.
def read_manifest(checkpoint: str | Path) -> dict[str, Any]:
    """Read a stage manifest and fail clearly when the checkpoint is incomplete."""

    path = Path(checkpoint) / MANIFEST_NAME
    if not path.is_file():
        raise FileNotFoundError(f"Checkpoint lineage manifest is missing: {path}")
    try:
        manifest = json.loads(path.read_text(encoding="utf-8"))
    except json.JSONDecodeError as error:
        raise ValueError(f"Invalid checkpoint manifest {path}: {error.msg}") from error
    if manifest.get("stage") not in LINEAGE:
        raise ValueError(f"Unknown checkpoint stage in {path}: {manifest.get('stage')!r}")
    return manifest


# FMg V.1, V.6 (checkpoint graph): require the preceding stage before starting a training transition.
def validate_input_checkpoint(checkpoint: str | Path, expected_stage: str) -> dict[str, Any]:
    """Ensure a trainer receives the exact preceding conceptual stage."""

    manifest = validate_checkpoint(checkpoint)
    if manifest["stage"] != expected_stage:
        raise ValueError(
            f"Expected a {expected_stage} checkpoint, got {manifest['stage']} at {Path(checkpoint)}"
        )
    return manifest


# FMg V.6: distinguish explicit continuation of learned SFT weights from a fresh SFT transition.
def validate_sft_continuation_checkpoint(checkpoint: str | Path) -> dict[str, Any]:
    """Require a valid learned SFT adapter for explicit SFT weight continuation."""
    manifest = validate_checkpoint(checkpoint)
    if manifest["stage"] != "sft":
        raise ValueError(f"SFT continuation requires an SFT checkpoint, got {manifest['stage']} at {checkpoint}")
    return manifest


# FMg V.5, V.9: verify a local checkpoint's metadata and required artifacts before loading; allow inference from any valid stage.
def validate_checkpoint(checkpoint: str | Path, *, check_context: bool = True) -> dict[str, Any]:
    """Validate any conceptual checkpoint without requiring a specific stage.

    Training transitions call ``validate_input_checkpoint`` because SFT must
    start from pretraining and DPO must start from SFT. Inference is different:
    it is useful to generate from any learned stage to observe how behavior
    changes across the lineage.
    """

    path = Path(checkpoint)
    if not path.is_dir():
        raise FileNotFoundError(f"Missing input checkpoint: {path}")
    manifest = read_manifest(path)
    stored = manifest.get("tokenizer", {}).get("fingerprint")
    actual = tokenizer_identity(path)["fingerprint"]
    if stored and stored != actual:
        raise ValueError(f"Tokenizer identity differs from the manifest at {path}")
    # Qwen tokenizer metadata is NOT required to equal the architecture context:
    # the actual training sequence limit is a separately configured experiment choice.
    if manifest["stage"] != "pretrained":
        from .model import base_checkpoint_for
        base_checkpoint_for(path)
        if not (path / "adapter_config.json").is_file():
            raise FileNotFoundError(f"LoRA adapter missing: {path}")
    return manifest


# FMg V.5: enforce compatible vocabulary and message encoding across stages by comparing semantic tokenizer fingerprints.
def assert_same_tokenizer(first: str | Path, second: str | Path) -> None:
    """Enforce the invariant that token IDs never change after pretraining starts."""

    left = tokenizer_identity(first)["fingerprint"]
    right = tokenizer_identity(second)["fingerprint"]
    if left != right:
        raise ValueError(f"Tokenizer identity differs between {first} and {second}")


# Express the parent checkpoint as a relative path so a copied lineage does not depend on the original machine's absolute directory.
def relative_parent(output: str | Path, parent: str | Path | None) -> str | None:
    """Represent lineage portably, e.g. ../01_base instead of a machine path."""

    if parent is None:
        return None
    return Path(os.path.relpath(Path(parent).resolve(), Path(output).resolve())).as_posix()


# FMg V.1, V.5-V.6, V.9: serialize a learned stage's parent/base links, dataset provenance, configuration, metrics and artifact identity.
def write_manifest(
    output: str | Path,
    *,
    stage: str,
    parent: str | Path | None,
    dataset: str | Path,
    seed: int,
    training_examples: int,
    validation_examples: int,
    training_steps: int,
    metrics: dict[str, Any],
    model: Any,
    tokenizer: Any,
    training_arguments: dict[str, Any],
    base_checkpoint: str | Path | None = None,
) -> dict[str, Any]:
    """Write complete provenance after a conceptual checkpoint is saved."""

    if stage not in LINEAGE:
        raise ValueError(f"Unknown checkpoint stage: {stage}")
    if LINEAGE[stage] is None and parent is not None:
        raise ValueError("The pretrained model checkpoint must not have a parent")
    continuation = bool(training_arguments.get("sft_continuation", False))
    if LINEAGE[stage] is not None:
        if parent is None:
            raise ValueError(f"The {stage} checkpoint requires a parent")
        if continuation:
            if stage != "sft":
                raise ValueError("Only SFT checkpoints can record SFT continuation")
            validate_sft_continuation_checkpoint(parent)
        else:
            validate_input_checkpoint(parent, LINEAGE[stage])

    destination = Path(output)
    manifest = {
        "stage": stage,
        "parent_checkpoint": relative_parent(destination, parent),
        "base_checkpoint": relative_parent(destination, base_checkpoint),
        "dataset": dataset_provenance(dataset),
        "seed": seed,
        "training_examples": training_examples,
        "validation_examples": validation_examples,
        "training_steps": training_steps,
        "metrics": _json_safe(metrics),
        "model": architecture_metadata(model.config),
        "tokenizer": tokenizer_identity(tokenizer),
        "context_length": int(architecture_metadata(model.config)["max_position_embeddings"] or 0),
        "tokenizer_model_max_length": int(getattr(tokenizer, "model_max_length", 0) or 0),
        "training_arguments": _json_safe(training_arguments),
        "library_versions": library_versions(),
    }
    (destination / MANIFEST_NAME).write_text(
        json.dumps(manifest, indent=2, ensure_ascii=False) + "\n", encoding="utf-8"
    )
    return manifest


# FMg V.1, V.6: verify the ordered pretrained/CPT/SFT/DPO checkpoint graph and shared tokenizer/base; optionally accept a prefix ending at SFT.
def validate_lineage(checkpoints: list[str | Path], *, allow_prefix: bool = False) -> None:
    """Validate stage parent links and shared base; optionally allow pre-DPO evaluation."""
    if len(checkpoints) != 4 and not (allow_prefix and len(checkpoints) == 3):
        raise ValueError("Lineage requires four checkpoints: pretrained, CPT, SFT, DPO (or first three with allow_prefix)")
    paths = [Path(p).resolve() for p in checkpoints]
    info = [validate_checkpoint(p) for p in paths]
    expected = list(LINEAGE)[:len(paths)]
    if [m["stage"] for m in info] != expected:
        raise ValueError(f"Expected checkpoint stages {expected}")
    if info[0]["parent_checkpoint"] is not None:
        raise ValueError("The pretrained checkpoint must have no parent")
    for index in range(1,len(paths)):
        declared=(paths[index]/info[index]["parent_checkpoint"]).resolve()
        if declared != paths[index-1]:
            raise ValueError(f"Incorrect checkpoint parent: {paths[index]}")
        base=(paths[index]/info[index]["base_checkpoint"]).resolve()
        if base != paths[0]:
            raise ValueError(f"Incorrect underlying pretrained base: {paths[index]}")
    if len({tokenizer_identity(p)["fingerprint"] for p in paths}) != 1:
        raise ValueError("Tokenizer fingerprint differs between stages")
    if len({json.dumps(m["model"],sort_keys=True) for m in info}) != 1:
        raise ValueError("Model architecture differs between stages")


# FMg V.5, V.9: record the resolved upstream model revision, architecture and tokenizer identity before adaptation starts.
def write_pretrained_manifest(
    output: str | Path, *, model_id: str, revision: str, tokenizer: Any, config: Any
) -> dict[str, Any]:
    """Record pinned upstream weights and tokenizer without loading model tensors."""
    destination=Path(output)
    result={
        "stage":"pretrained",
        "parent_checkpoint":None,
        "base_checkpoint":None,
        "source_model_id":model_id,
        "source_revision":revision,
        "training_examples":0,
        "training_steps":0,
        "model":architecture_metadata(config),
        "tokenizer":tokenizer_identity(tokenizer),
        "context_length":int(architecture_metadata(config)["max_position_embeddings"] or 0),
        "tokenizer_model_max_length":int(getattr(tokenizer,"model_max_length",0) or 0),
        "library_versions":library_versions(),
    }
    (destination/MANIFEST_NAME).write_text(
        json.dumps(result,ensure_ascii=False,indent=2)+"\n",encoding="utf-8")
    return result
