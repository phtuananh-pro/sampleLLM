"""Readable checkpoint summaries printed around every learned transition."""

from __future__ import annotations

from pathlib import Path
from typing import Any

import torch

from .checkpoint_manifest import read_manifest
from .model import architecture_metadata, count_parameters


# Display a field only when the corresponding checkpoint metadata actually exists.
def _print_field(label: str, value: Any) -> None:
    """Print only metrics that genuinely exist; never fabricate placeholders."""

    if value is not None:
        print(f"{label + ':':<24}{value}")


# FMg V.1, V.5, V.9: expose a loaded checkpoint's stage, architecture, parameter counts and recorded training information for inspection.
def print_checkpoint_summary(
    path: str | Path,
    model: Any,
    *,
    heading: str,
    manifest: dict[str, Any] | None = None,
    extra: dict[str, Any] | None = None,
) -> None:
    """Display architecture, learned-state lineage, and real training metrics."""

    checkpoint = Path(path)
    if manifest is None and (checkpoint / "stage_manifest.json").is_file():
        manifest = read_manifest(checkpoint)
    manifest = manifest or {}
    architecture = architecture_metadata(model.config)
    total, trainable = count_parameters(model)
    first_parameter = next(model.parameters(), None)

    print(f"\n=== {heading} " + "=" * max(1, 55 - len(heading)))
    _print_field("path", checkpoint)
    _print_field("stage", manifest.get("stage"))
    _print_field("parent checkpoint", manifest.get("parent_checkpoint"))
    _print_field("model type", architecture["model_type"])
    _print_field("layers", architecture["num_hidden_layers"])
    _print_field("hidden size", architecture["hidden_size"])
    _print_field("attention heads", architecture["num_attention_heads"])
    _print_field("KV heads", architecture["num_key_value_heads"])
    _print_field("context length", architecture["max_position_embeddings"])
    _print_field("vocabulary", architecture["vocab_size"])
    _print_field("total parameters", f"{total:,}")
    _print_field("trainable parameters", f"{trainable:,}")
    # Saved model sizes complement parameter counts; never estimate bytes
    # from dtype when the real checkpoint files are available.
    weight_bytes = sum(
        item.stat().st_size for item in checkpoint.glob("*")
        if item.is_file() and item.name.endswith((".safetensors", ".bin"))
    ) if checkpoint.is_dir() else 0
    if weight_bytes:
        _print_field("weights on disk", f"{weight_bytes / (1024 ** 2):.2f} MiB")
    if first_parameter is not None:
        _print_field("dtype", str(first_parameter.dtype).replace("torch.", ""))
        _print_field("device", first_parameter.device)
    for key, value in (extra or {}).items():
        _print_field(key.replace("_", " "), value)
    print("=" * 64)


# Load a checkpoint in frozen inference mode and report its actual model/manifest metadata.
def describe_checkpoint(path: str | Path, *, heading: str = "CHECKPOINT") -> None:
    """CLI-friendly inspection that loads the local checkpoint independently."""

    from .model import load_checkpoint

    model = load_checkpoint(path, trainable=False)
    print_checkpoint_summary(path, model, heading=heading)


# Provide a CLI for inspecting one checkpoint artifact.
def main() -> None:
    import argparse

    parser = argparse.ArgumentParser(description="Inspect a sampleLLM conceptual checkpoint")
    parser.add_argument("checkpoint")
    args = parser.parse_args()
    describe_checkpoint(args.checkpoint)


if __name__ == "__main__":
    main()
