"""Load Qwen3.5 pretrained weights and optional *cumulative* LoRA adapters.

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
                "in_proj_qkv", "in_proj_z", "in_proj_b", "in_proj_a", "out_proj",
                "gate_proj", "up_proj", "down_proj"]
MODEL_ID = "Qwen/Qwen3.5-2B-Base"
MODEL_IDS = {"0.8B": "Qwen/Qwen3.5-0.8B-Base", "2B": MODEL_ID}


# FMg V.5 (memory accounting), V.9 (weight precision): choose FP32 for CPU, BF16 on supported CUDA devices or FP16 otherwise.
def training_dtype(device: str = "auto") -> torch.dtype:
    use_cuda = device == "cuda" or (device == "auto" and torch.cuda.is_available())
    if device == "cuda" and not torch.cuda.is_available():
        raise RuntimeError("--device cuda requested but CUDA is unavailable")
    if not use_cuda:
        return torch.float32
    return torch.bfloat16 if torch.cuda.is_bf16_supported() else torch.float16


# FMg V.6 (checkpoint graph): resolve a cumulative adapter's frozen pretrained backbone from its stage manifest.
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


# FMg V.5-V.6, V.9: load the matching Qwen text backbone and, for learned stages, attach the saved PEFT adapter with the requested trainability.
def load_checkpoint(path: str | Path, *, trainable: bool = False, dtype=None) -> Any:
    from .checkpoint_manifest import read_manifest
    path = Path(path).resolve()
    info = read_manifest(path)
    base = base_checkpoint_for(path)
    base_info = read_manifest(base)
    source = base_info.get("source_model_id")
    if source and source not in MODEL_IDS.values():
        raise ValueError(f"Expected a supported Qwen3.5 Base model; found {source}. Archive the old checkpoint directory and download a fresh base.")
    kwargs = dict(local_files_only=True, dtype=dtype or training_dtype(),
                  attn_implementation="sdpa")
    if source in MODEL_IDS.values():
        # Transformers extracts the text-only causal LM from the composite
        # Qwen3.5 config/weights. Reject silently initialized text parameters.
        model, loading = AutoModelForCausalLM.from_pretrained(
            base, output_loading_info=True, **kwargs)
        if model.config.model_type != "qwen3_5_text":
            raise RuntimeError(f"Expected Qwen3.5 text model, got {model.config.model_type}")
        missing = set(loading.get("missing_keys", []))
        if model.get_input_embeddings().weight.data_ptr() == model.get_output_embeddings().weight.data_ptr():
            missing.discard("lm_head.weight")
        if missing or loading.get("mismatched_keys") or loading.get("error_msgs"):
            raise RuntimeError(f"Incomplete text model loading: {loading}")
    else:
        model = AutoModelForCausalLM.from_pretrained(base, **kwargs)
    if info["stage"] != "pretrained":
        if not (path / "adapter_config.json").is_file():
            raise FileNotFoundError(f"Missing LoRA adapter_config.json: {path}")
        model = PeftModel.from_pretrained(model, path, is_trainable=trainable, local_files_only=True)
    if not trainable:
        model.requires_grad_(False)
        model.eval()
    return model


# FMg V.6 (parameter-efficient adaptation): create trainable low-rank updates for targeted projections while retaining the pretrained backbone; rank and alpha control adapter capacity/scaling.
def create_lora_model(
    base_path: str | Path, *, device: str = "auto",
    rank: int = 16, alpha: int = 32, dropout: float = 0.05,
) -> Any:
    if rank < 1 or alpha < 1 or not 0 <= dropout < 1:
        raise ValueError("Invalid LoRA rank, alpha or dropout")
    model = load_checkpoint(base_path, trainable=False, dtype=training_dtype(device))
    # Match actual linear modules, including hybrid DeltaNet projections.
    targets = [name for name, module in model.named_modules()
               if isinstance(module, torch.nn.Linear) and name.rsplit(".", 1)[-1] in LORA_TARGETS]
    if not targets or not any(".linear_attn." in name for name in targets):
        raise RuntimeError("Expected Qwen3.5 hybrid attention LoRA targets were not found")
    config = LoraConfig(
        r=rank, lora_alpha=alpha, lora_dropout=dropout,
        target_modules=targets, bias="none",
        task_type=TaskType.CAUSAL_LM,
    )
    return get_peft_model(model, config)


# FMg V.5-V.6: count total parameter elements and the subset requiring gradients to quantify PEFT's trainable footprint.
def count_parameters(model: Any) -> tuple[int, int]:
    total = sum(p.numel() for p in model.parameters())
    trainable = sum(p.numel() for p in model.parameters() if p.requires_grad)
    return total, trainable


# FMg V.5: extract the text-model dimensions and configuration rather than confusing the multimodal wrapper with the trained text backbone.
def architecture_metadata(config: Any) -> dict[str, Any]:
    # Upstream config is multimodal; the loaded model uses its text config.
    config = getattr(config, "text_config", None) or config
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


# Read architecture identity from the local base configuration or the learned checkpoint's recorded metadata.
def checkpoint_architecture(path: str | Path) -> dict[str, Any]:
    from .checkpoint_manifest import read_manifest
    path = Path(path)
    if read_manifest(path)["stage"] == "pretrained":
        config = AutoConfig.from_pretrained(path, local_files_only=True)
    else:
        config = AutoConfig.from_pretrained(base_checkpoint_for(path), local_files_only=True)
    return architecture_metadata(config)


# FMg V.9 (artifact compatibility): reject checkpoint pairs whose recorded model architecture differs.
def assert_same_architecture(first: str | Path, second: str | Path) -> None:
    if checkpoint_architecture(first) != checkpoint_architecture(second):
        raise ValueError(f"Model architecture differs between {first} and {second}")
