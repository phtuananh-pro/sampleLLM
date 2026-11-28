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


# FMg V.5 (training recipe): seed Python, PyTorch and Transformers for traceable runs; seeding alone does not guarantee bitwise-identical GPU results.
def seed_everything(seed: int) -> None:
    """Seed Python, PyTorch, and Transformers for traceable teaching runs."""

    random.seed(seed)
    torch.manual_seed(seed)
    set_seed(seed)


# Resolve the requested training device before constructing Trainer arguments and reject unavailable CUDA.
def resolve_use_cpu(device: str) -> bool:
    """Resolve an explicit/automatic device choice before Trainer construction."""

    if device == "cuda" and not torch.cuda.is_available():
        raise RuntimeError("--device cuda was requested, but CUDA is not available")
    return device == "cpu" or (device == "auto" and not torch.cuda.is_available())


# FMg V.5 (checkpoints): choose a sibling staging path that preserves relative lineage references when renamed to the final destination.
def pending_output(output: str | Path) -> Path:
    """Sibling staging directory; same relative parent links as final checkpoint."""
    destination = Path(output)
    return destination.parent / f".pending-{destination.name}"


# Preflight checkpoint publication before expensive computation; reject unintended overwrites and preserve any existing output.
def prepare_output(output: str | Path, *, overwrite: bool = False) -> tuple[Path, Path]:
    """Preflight before expensive training. Never touch an existing checkpoint."""
    destination = Path(output)
    if destination.exists():
        if not overwrite:
            raise FileExistsError(
                f"Output checkpoint already exists: {destination}. "
                "Use --overwrite-checkpoint to archive and replace it AFTER successful training."
            )
        if not destination.is_dir() or destination.is_symlink():
            raise ValueError(f"Refusing to replace a non-directory or symlink: {destination}")
    if destination.name in {"", ".", ".."}:
        raise ValueError(f"Invalid checkpoint output path: {destination}")
    destination.parent.mkdir(parents=True, exist_ok=True)
    trainer_dir = destination.parent / f".trainer-{destination.name}"
    pending = pending_output(destination)
    for path in (trainer_dir, pending):
        if path.exists():
            raise FileExistsError(
                f"Previous incomplete training workspace exists: {path}. "
                "Inspect it before removing it manually; --overwrite-checkpoint "
                "does not erase unfinished work."
            )
    return destination, trainer_dir


# FMg V.5, V.9: publish a fully staged checkpoint, archive the previous checkpoint when replacing it and restore it if publication fails.
def publish_output(staged: str | Path, destination: str | Path, *, overwrite: bool = False) -> Path | None:
    """Publish only an already-saved checkpoint; archive old weights on replacement.

    The previous checkpoint remains usable throughout training. Once the new
    checkpoint is ready, rename old -> unique backup, staged -> destination.
    Restore the old checkpoint if the publish move fails. Never delete backups.
    """
    staged, destination = Path(staged), Path(destination)
    if staged != pending_output(destination) or not staged.is_dir() or staged.is_symlink():
        raise ValueError(f"Unexpected or missing staged checkpoint: {staged}")
    if not (staged / "stage_manifest.json").is_file():
        raise ValueError(f"Staged checkpoint lacks stage_manifest.json: {staged}")
    backup = None
    if destination.exists():
        if not overwrite:
            raise FileExistsError(f"Refusing to overwrite checkpoint: {destination}")
        if not destination.is_dir() or destination.is_symlink():
            raise ValueError(f"Refusing to replace non-directory/symlink checkpoint: {destination}")
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        backup = destination.with_name(f"{destination.name}.backup-{timestamp}")
        index = 2
        while backup.exists():
            backup = destination.with_name(f"{destination.name}.backup-{timestamp}-{index}")
            index += 1
        destination.rename(backup)
    try:
        staged.rename(destination)
    except BaseException:
        if backup is not None and not destination.exists():
            backup.rename(destination)
        raise
    if backup is not None:
        print(f"[{clock_timestamp()}] Archived previous checkpoint: {backup}", flush=True)
    return backup


# Remove only the known disposable Trainer workspace after successful checkpoint export.
def cleanup_trainer_dir(path: str | Path) -> None:
    """Remove only the known disposable Trainer directory after successful export."""

    candidate = Path(path).resolve()
    if not candidate.name.startswith(".trainer-"):
        raise ValueError(f"Refusing to remove unexpected directory: {candidate}")
    if candidate.exists():
        shutil.rmtree(candidate)


# Keep serializable scalar measurements and optionally namespace them by training or evaluation phase.
def useful_metrics(metrics: dict[str, Any], *, prefix: str | None = None) -> dict[str, Any]:
    """Keep real scalar metrics and optionally add a distinguishing prefix."""

    clean: dict[str, Any] = {}
    for key, value in metrics.items():
        if hasattr(value, "item"):
            value = value.item()
        if isinstance(value, (str, int, float, bool)) or value is None:
            clean[f"{prefix}_{key}" if prefix else key] = value
    return clean

# Produce a local timezone-aware timestamp for training progress logs.
def clock_timestamp() -> str:
    """Human-readable ISO timestamp in the machine's local timezone."""
    return datetime.now().astimezone().isoformat(timespec="seconds")


# Render elapsed wall time in HH:MM:SS for progress and ETA reporting.
def format_duration(seconds: float) -> str:
    """Elapsed duration in HH:MM:SS, including multi-hour GPU training."""
    amount = max(0, int(seconds))
    hours, remainder = divmod(amount, 3600)
    minutes, secs = divmod(remainder, 60)
    return f"{hours:02d}:{minutes:02d}:{secs:02d}"


# FMg V.5 (optimizer steps), V.7 (observability): observe the Trainer's actual optimizer-step progress without changing its training schedule.
class TrainingProgressCallback(TrainerCallback):
    """Log real optimizer-step progress without altering the training schedule.

    HF TrainerState.max_steps is the resolved total (handles max_steps and
    epoch-based runs). Entries are emitted at the Trainer's logging cadence.
    ETA is only a rough extrapolation from observed optimizer steps.
    """

    # Store the stage label and initialize the progress timer state.
    def __init__(self, stage: str):
        self.stage = stage.upper()
        self.started_at: float | None = None

    # Start the monotonic clock and report the Trainer-resolved optimizer-step and epoch budget.
    def on_train_begin(self, args: Any, state: Any, control: Any, **kwargs: Any) -> Any:
        self.started_at = time.perf_counter()
        print(
            f"[{clock_timestamp()}] {self.stage} training started | "
            f"step 0/{state.max_steps} | epochs planned={args.num_train_epochs:g}",
            flush=True,
        )
        return control

    # Report training-step metrics, elapsed time and approximate remaining time at the Trainer's logging cadence; skip irrelevant evaluation logs and duplicate worker output.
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

    # Report completed optimizer steps and total elapsed training time from the same timer.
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
