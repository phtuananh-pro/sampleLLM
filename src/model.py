"""Hugging Face model helpers; no Transformer mechanism is reimplemented here.

Part IV explains attention internals.  This Part V repository instead makes
checkpoint state transitions visible while relying on the standard Llama
implementation for the architecture itself.
"""

from __future__ import annotations

import json
from pathlib import Path
from typing import Any

from transformers import AutoConfig, AutoModelForCausalLM, LlamaConfig


def load_model_recipe(path: str | Path) -> dict[str, Any]:
    """Read the small architecture recipe used only for random initialization."""

    source = Path(path)
    if not source.is_file():
        raise FileNotFoundError(f"Missing model config: {source}")
    recipe = json.loads(source.read_text(encoding="utf-8"))
    required = {
        "hidden_size",
        "intermediate_size",
        "num_hidden_layers",
        "num_attention_heads",
        "num_key_value_heads",
        "max_position_embeddings",
    }
    missing = sorted(required - recipe.keys())
    if missing:
        raise ValueError(f"Model config {source} is missing: {', '.join(missing)}")
    return recipe


def create_random_model(recipe_path: str | Path, tokenizer: Any):
    """Create a Llama causal LM from random weights—never downloaded weights."""

    recipe = load_model_recipe(recipe_path)
    config = LlamaConfig(
        vocab_size=len(tokenizer),
        hidden_size=recipe["hidden_size"],
        intermediate_size=recipe["intermediate_size"],
        num_hidden_layers=recipe["num_hidden_layers"],
        num_attention_heads=recipe["num_attention_heads"],
        num_key_value_heads=recipe["num_key_value_heads"],
        max_position_embeddings=recipe["max_position_embeddings"],
        rms_norm_eps=recipe.get("rms_norm_eps", 1e-5),
        rope_theta=recipe.get("rope_theta", 10_000.0),
        attention_bias=False,
        tie_word_embeddings=recipe.get("tie_word_embeddings", False),
        bos_token_id=tokenizer.bos_token_id,
        eos_token_id=tokenizer.eos_token_id,
        pad_token_id=tokenizer.pad_token_id,
    )
    return AutoModelForCausalLM.from_config(config)


def load_checkpoint(path: str | Path, *, trainable: bool = True):
    """Load a complete conceptual checkpoint from local save_pretrained files."""

    checkpoint = Path(path)
    if not checkpoint.is_dir():
        raise FileNotFoundError(f"Missing input checkpoint: {checkpoint}")
    if not (checkpoint / "stage_manifest.json").is_file():
        raise ValueError(f"Not a conceptual checkpoint (stage_manifest.json missing): {checkpoint}")
    model = AutoModelForCausalLM.from_pretrained(checkpoint, local_files_only=True)
    model.requires_grad_(trainable)
    if not trainable:
        model.eval()
    return model


def count_parameters(model: Any) -> tuple[int, int]:
    """Return total and currently trainable parameter counts."""

    total = sum(parameter.numel() for parameter in model.parameters())
    trainable = sum(parameter.numel() for parameter in model.parameters() if parameter.requires_grad)
    return total, trainable


def architecture_metadata(config: Any) -> dict[str, Any]:
    """Extract the architecture fields readers compare across checkpoints."""

    return {
        "model_type": getattr(config, "model_type", None),
        "vocab_size": getattr(config, "vocab_size", None),
        "hidden_size": getattr(config, "hidden_size", None),
        "intermediate_size": getattr(config, "intermediate_size", None),
        "num_hidden_layers": getattr(config, "num_hidden_layers", None),
        "num_attention_heads": getattr(config, "num_attention_heads", None),
        "num_key_value_heads": getattr(config, "num_key_value_heads", None),
        "max_position_embeddings": getattr(config, "max_position_embeddings", None),
    }


def checkpoint_architecture(path: str | Path) -> dict[str, Any]:
    """Inspect architecture metadata without loading model weights."""

    config = AutoConfig.from_pretrained(path, local_files_only=True)
    return architecture_metadata(config)


def assert_same_architecture(first: str | Path, second: str | Path) -> None:
    """Fail rather than silently post-train an incompatible architecture."""

    left = checkpoint_architecture(first)
    right = checkpoint_architecture(second)
    if left != right:
        raise ValueError(f"Model architecture differs between {first} and {second}")
