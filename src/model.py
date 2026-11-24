"""Load Qwen3 pretrained weights and optional *cumulative* LoRA adapters.

Stages are lightweight: 00_pretrained contains the downloaded frozen weights;
01_cpt / 02_sft / 03_dpo each store an independently loadable cumulative LoRA
adapter plus the SAME tokenizer. Never merge and overwrite the source weights.
"""
from __future__ import annotations
from pathlib import Path
from typing import Any
import torch
from transformers import AutoConfig, AutoModelForCausalLM
from peft import LoraConfig, PeftModel, TaskType, get_peft_model


LORA_TARGETS = ["q_proj", "k_proj", "v_proj", "o_proj",
                "gate_proj", "up_proj", "down_proj"]


def training_dtype(device: str = "auto") -> torch.dtype:
    use_cuda = device == "cuda" or (device == "auto" and torch.cuda.is_available())
    if device == "cuda" and not torch.cuda.is_available():
        raise RuntimeError("--device cuda requested but CUDA is unavailable")
    if not use_cuda:
        return torch.float32
    return torch.bfloat16 if torch.cuda.is_bf16_supported() else torch.float16


def base_checkpoint_for(path: str | Path) -> Path:
    from .checkpoint_manifest import read_manifest
    path = Path(path).resolve()
    info = read_manifest(path)
    if info["stage"] == "pretrained":
        return path
    relative = info.get("base_checkpoint")
    if not isinstance(relative, str) or not relative:
        raise ValueError(f"{path}: missing base_checkpoint in adapter manifest")
    root = (path / relative).resolve()
    if read_manifest(root)["stage"] != "pretrained":
        raise ValueError(f"{path}: base_checkpoint does not point to a pretrained checkpoint")
    return root


def load_checkpoint(path: str | Path, *, trainable: bool = False, dtype=None) -> Any:
    from .checkpoint_manifest import read_manifest
    path = Path(path).resolve()
    info = read_manifest(path)
    base = base_checkpoint_for(path)
    model = AutoModelForCausalLM.from_pretrained(
        base, local_files_only=True, dtype=dtype or training_dtype(),
        attn_implementation="sdpa",
    )
    if info["stage"] != "pretrained":
        if not (path / "adapter_config.json").is_file():
            raise FileNotFoundError(f"Missing LoRA adapter_config.json: {path}")
        model = PeftModel.from_pretrained(model, path, is_trainable=trainable, local_files_only=True)
    if not trainable:
        model.requires_grad_(False)
        model.eval()
    return model


def create_lora_model(
    base_path: str | Path, *, device: str = "auto",
    rank: int = 16, alpha: int = 32, dropout: float = 0.05,
) -> Any:
    if rank < 1 or alpha < 1 or not 0 <= dropout < 1:
        raise ValueError("Invalid LoRA rank, alpha or dropout")
    model = load_checkpoint(base_path, trainable=False, dtype=training_dtype(device))
    config = LoraConfig(
        r=rank, lora_alpha=alpha, lora_dropout=dropout,
        target_modules=LORA_TARGETS, bias="none",
        task_type=TaskType.CAUSAL_LM,
    )
    return get_peft_model(model, config)


def count_parameters(model: Any) -> tuple[int, int]:
    total = sum(p.numel() for p in model.parameters())
    trainable = sum(p.numel() for p in model.parameters() if p.requires_grad)
    return total, trainable


def architecture_metadata(config: Any) -> dict[str, Any]:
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
    from .checkpoint_manifest import read_manifest
    path = Path(path)
    if read_manifest(path)["stage"] == "pretrained":
        config = AutoConfig.from_pretrained(path, local_files_only=True)
    else:
        config = AutoConfig.from_pretrained(base_checkpoint_for(path), local_files_only=True)
    return architecture_metadata(config)


def assert_same_architecture(first: str | Path, second: str | Path) -> None:
    if checkpoint_architecture(first) != checkpoint_architecture(second):
        raise ValueError(f"Model architecture differs between {first} and {second}")
