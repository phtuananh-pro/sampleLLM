"""Tiny shared mechanics for the three trainers, not a training framework."""

from __future__ import annotations

import random
import shutil
from pathlib import Path
from typing import Any

import torch
from transformers import set_seed


def seed_everything(seed: int) -> None:
    """Seed Python, PyTorch, and Transformers for traceable teaching runs."""

    random.seed(seed)
    torch.manual_seed(seed)
    set_seed(seed)


def resolve_use_cpu(device: str) -> bool:
    """Resolve an explicit/automatic device choice before Trainer construction."""

    if device == "cuda" and not torch.cuda.is_available():
        raise RuntimeError("--device cuda was requested, but CUDA is not available")
    return device == "cpu" or (device == "auto" and not torch.cuda.is_available())


def prepare_output(output: str | Path) -> tuple[Path, Path]:
    """Protect conceptual checkpoints and isolate disposable Trainer state."""

    destination = Path(output)
    if destination.exists():
        raise FileExistsError(
            f"Output checkpoint already exists: {destination}. Refusing to overwrite learned state."
        )
    destination.parent.mkdir(parents=True, exist_ok=True)
    trainer_dir = destination.parent / f".trainer-{destination.name}"
    if trainer_dir.exists():
        raise FileExistsError(
            f"Temporary trainer directory already exists: {trainer_dir}. Remove it after checking the prior run."
        )
    return destination, trainer_dir


def cleanup_trainer_dir(path: str | Path) -> None:
    """Remove only the known disposable Trainer directory after successful export."""

    candidate = Path(path).resolve()
    if not candidate.name.startswith(".trainer-"):
        raise ValueError(f"Refusing to remove unexpected directory: {candidate}")
    if candidate.exists():
        shutil.rmtree(candidate)


def useful_metrics(metrics: dict[str, Any], *, prefix: str | None = None) -> dict[str, Any]:
    """Keep real scalar metrics and optionally add a distinguishing prefix."""

    clean: dict[str, Any] = {}
    for key, value in metrics.items():
        if hasattr(value, "item"):
            value = value.item()
        if isinstance(value, (str, int, float, bool)) or value is None:
            clean[f"{prefix}_{key}" if prefix else key] = value
    return clean
