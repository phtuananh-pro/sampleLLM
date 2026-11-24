"""Tiny shared mechanics for the three trainers, not a training framework."""

from __future__ import annotations

import random
import shutil
import time
from datetime import datetime
from pathlib import Path
from typing import Any

import torch
from transformers import TrainerCallback, set_seed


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

def clock_timestamp() -> str:
    """Human-readable ISO timestamp in the machine's local timezone."""
    return datetime.now().astimezone().isoformat(timespec="seconds")


def format_duration(seconds: float) -> str:
    """Elapsed duration in HH:MM:SS, including multi-hour GPU training."""
    amount = max(0, int(seconds))
    hours, remainder = divmod(amount, 3600)
    minutes, secs = divmod(remainder, 60)
    return f"{hours:02d}:{minutes:02d}:{secs:02d}"


class TrainingProgressCallback(TrainerCallback):
    """Log real optimizer-step progress without altering the training schedule.

    HF TrainerState.max_steps is the resolved total (handles max_steps and
    epoch-based runs). Entries are emitted at the Trainer's logging cadence.
    ETA is only a rough extrapolation from observed optimizer steps.
    """

    def __init__(self, stage: str):
        self.stage = stage.upper()
        self.started_at: float | None = None

    def on_train_begin(self, args: Any, state: Any, control: Any, **kwargs: Any) -> Any:
        self.started_at = time.perf_counter()
        print(
            f"[{clock_timestamp()}] {self.stage} training started | "
            f"step 0/{state.max_steps} | epochs planned={args.num_train_epochs:g}",
            flush=True,
        )
        return control

    def on_log(
        self, args: Any, state: Any, control: Any, logs: dict[str, Any] | None = None,
        **kwargs: Any,
    ) -> Any:
        if self.started_at is None or not logs or not getattr(state, "is_world_process_zero", True):
            return control
        # Only per-update logs, never initialization/evaluation/final summaries.
        if "loss" not in logs and "learning_rate" not in logs:
            return control
        current = int(state.global_step)
        total = int(state.max_steps)
        elapsed = max(0.0, time.perf_counter() - self.started_at)
        remaining = (elapsed * (total - current) / current) if current > 0 and total >= current else None
        fields = [
            f"[{clock_timestamp()}] {self.stage}",
            f"step {current}/{total}",
            f"epoch={float(getattr(state, 'epoch', 0) or 0):.2f}",
        ]
        for key, label in (("loss", "loss"), ("grad_norm", "grad_norm"), ("learning_rate", "lr")):
            value = logs.get(key)
            if isinstance(value, (int, float)):
                fields.append(f"{label}={value:.6g}")
        fields.append(f"elapsed={format_duration(elapsed)}")
        fields.append(f"ETA={format_duration(remaining) if remaining is not None else 'unknown'}")
        print(" | ".join(fields), flush=True)
        return control

    def on_train_end(self, args: Any, state: Any, control: Any, **kwargs: Any) -> Any:
        if self.started_at is not None and getattr(state, "is_world_process_zero", True):
            elapsed = time.perf_counter() - self.started_at
            print(
                f"[{clock_timestamp()}] {self.stage} training finished | "
                f"step {state.global_step}/{state.max_steps} | "
                f"training time={format_duration(elapsed)}",
                flush=True,
            )
        return control
