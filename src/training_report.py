"""Measured, human-readable reports for every completed training stage.

This module is independent of Trainer and torch imports so report formatting and
CUDA accounting can be tested without weights, a CUDA runtime or a GPU.
"""
from __future__ import annotations

import json
import math
import platform
import sys
from contextlib import nullcontext
from datetime import datetime
from pathlib import Path
from typing import Any


ROOT = Path(__file__).resolve().parents[1]
MIB = 1024 ** 2


# FMg V.5 (memory accounting): reset CUDA allocator peaks before model loading to measure the stage's PyTorch-managed memory footprint.
def start_cuda_peaks(cuda: Any, enabled: bool) -> dict[str, Any]:
    """Reset allocator high-water marks before model load, on visible GPUs."""
    if not enabled:
        return {"status": "not applicable (CPU)", "devices": []}
    devices = []
    try:
        count = cuda.device_count()
        for index in range(count):
            try:
                device = f"cuda:{index}"
                context = cuda.device(device) if hasattr(cuda, "device") else nullcontext()
                with context:
                    # Use explicit device objects and an active device context;
                    # some CUDA runtimes reject allocator queries made against
                    # an implicit/current device while the model is still on CPU.
                    cuda.reset_peak_memory_stats(device)
                    name = cuda.get_device_name(device)
                    total = int(cuda.get_device_properties(device).total_memory)
                devices.append({"index": index, "name": name, "total_bytes": total})
            except Exception as exc:
                devices.append({"index": index, "error": str(exc)})
    except Exception as exc:
        return {"status": "unavailable", "error": str(exc), "devices": devices}
    return {"status": "tracking" if devices else "unavailable", "devices": devices}


# FMg V.5: retrieve allocated and reserved VRAM high-water marks per visible GPU; these exclude external GPU allocations and other processes.
def read_cuda_peaks(cuda: Any, tracking: dict[str, Any]) -> dict[str, Any]:
    """Read PyTorch allocator peaks, not NVML total GPU or other-process use."""
    if tracking["status"] != "tracking":
        return tracking
    results = []
    for original in tracking["devices"]:
        row = dict(original)
        if "error" not in row:
            try:
                device = f"cuda:{row['index']}"
                context = cuda.device(device) if hasattr(cuda, "device") else nullcontext()
                with context:
                    row["peak_allocated_bytes"] = int(cuda.max_memory_allocated(device))
                    row["peak_reserved_bytes"] = int(cuda.max_memory_reserved(device))
            except Exception as exc:
                row["error"] = str(exc)
        results.append(row)
    return {
        "status": "measured" if any("peak_allocated_bytes" in r for r in results) else "unavailable",
        "devices": results,
    }


# Generate a timestamped, collision-resistant path for a stage's local Markdown report.
def stage_report_path(stage: str, started: datetime, root: Path = ROOT) -> Path:
    # Microseconds distinguish separate runs even when launched in the same second.
    return root / "reports" / f"train_{stage}_{started:%Y-%m-%d_%H-%M-%S_%f}.md"


# Format a measured duration while distinguishing unavailable measurements from zero seconds.
def duration(seconds: Any) -> str:
    if not isinstance(seconds, (int, float)) or not math.isfinite(seconds):
        return "not recorded"
    value = max(0, int(seconds))
    hours, remainder = divmod(value, 3600)
    minutes, secs = divmod(remainder, 60)
    return f"{hours:02d}:{minutes:02d}:{secs:02d}"


# Render a metric or structured value safely inside a Markdown table without inventing missing values.
def display(value: Any) -> str:
    if value is None:
        return "not recorded"
    if isinstance(value, float):
        return f"{value:.6g}"
    if isinstance(value, (dict, list, tuple)):
        value = json.dumps(value, ensure_ascii=False, default=str)
    return str(value).replace("|", r"\|").replace("\n", " ")


# Append a consistent two-column Markdown table to the report.
def table(lines: list[str], rows: list[tuple[str, Any]]) -> None:
    lines.extend(["| Field | Value |", "| --- | --- |"])
    lines.extend(f"| {display(key)} | {display(value)} |" for key, value in rows)
    lines.append("")


# FMg V.5: report allocator scope, capacity, peak allocated/reserved VRAM and any measurement errors for each GPU.
def memory_lines(memory: dict[str, Any]) -> list[str]:
    lines = [
        f"- Status: {display(memory.get('status'))}",
        "- Scope: PyTorch CUDA allocator high-water marks from before model load through final validation.",
        "- Allocated = live tensor memory; reserved = allocator-managed VRAM (includes cached blocks).",
        "- Excludes non-PyTorch allocations and other processes; not whole-device peak usage.",
    ]
    if memory.get("error"):
        lines.append(f"- Measurement error: {display(memory['error'])}")
    devices = memory.get("devices", [])
    if devices:
        lines.extend(["", "| CUDA device | Capacity (MiB) | Peak allocated (MiB) | Peak reserved (MiB) | Reserved / capacity |",
                      "| --- | ---: | ---: | ---: | ---: |"])
        for row in devices:
            # Convert a recorded byte count to MiB, or identify the missing measurement.
            def mib(key: str) -> str:
                return f"{row[key] / MIB:.2f}" if key in row else "not recorded"
            total = row.get("total_bytes", 0)
            reserved = row.get("peak_reserved_bytes")
            fraction = f"{100 * reserved / total:.1f}%" if total and reserved is not None else "not recorded"
            label = f"cuda:{row['index']} {row.get('name', '')}".strip()
            if "error" in row:
                label += f" (measurement error: {row['error']})"
            lines.append(f"| {display(label)} | {mib('total_bytes')} | {mib('peak_allocated_bytes')} | {mib('peak_reserved_bytes')} | {fraction} |")
    return lines


# FMg V.1, V.5, V.7: assemble provenance, recipe, training/validation metrics, checkpoint information, hardware and elapsed time for one completed stage.
def render_stage_report(*, started: datetime, finished: datetime, elapsed_seconds: float,
                        manifest: dict[str, Any], output: Path, backup: Path | None,
                        cli_arguments: dict[str, Any], hardware: dict[str, Any]) -> str:
    metrics = manifest.get("metrics", {})
    stage = manifest["stage"].upper()
    lines = [
        f"# sampleLLM {stage} training report", "",
        "- Status: **completed**",
        f"- Started: {started.isoformat(timespec='seconds')}",
        f"- Finished: {finished.isoformat(timespec='seconds')}",
        f"- Total stage elapsed: {duration(elapsed_seconds)}",
        f"- Trainer runtime (including scheduled evaluation/save): {duration(metrics.get('train_train_runtime'))}",
        f"- Initial validation runtime: {duration(metrics.get('initial_eval_runtime'))}",
        f"- Final validation runtime: {duration(metrics.get('final_eval_runtime'))}",
        f"- Published checkpoint: {output}",
        f"- Previous checkpoint archive: {backup if backup is not None else 'none'}",
        f"- Parent checkpoint: {manifest.get('parent_checkpoint')}",
        f"- Base checkpoint: {manifest.get('base_checkpoint')}", "",
        "## Main metrics", "",
    ]
    initial = metrics.get("initial_eval_loss")
    final = metrics.get("final_eval_loss")
    improvement = ((initial - final) / initial * 100
                   if isinstance(initial, (int, float)) and initial > 0
                   and isinstance(final, (int, float)) else None)
    rows = [
        ("Training loss (mean over run)", metrics.get("train_train_loss")),
        ("Initial validation loss", initial),
        ("Final validation loss (published weights)", final),
        ("Validation loss improvement", f"{improvement:+.2f}%" if improvement is not None else None),
        ("Optimizer steps completed", manifest.get("training_steps")),
        ("Training examples", manifest.get("training_examples")),
        ("Validation examples", manifest.get("validation_examples")),
        ("Epochs completed", metrics.get("train_epoch")),
    ]
    for label, key in [
        ("Best validation loss", "best_eval_loss"),
        ("Best Trainer checkpoint", "best_model_checkpoint"),
        ("Training token accuracy", "train_mean_token_accuracy"),
        ("Initial validation token accuracy", "initial_eval_mean_token_accuracy"),
        ("Final validation token accuracy", "final_eval_mean_token_accuracy"),
        ("Training entropy", "train_entropy"),
        ("Final validation entropy", "final_eval_entropy"),
        ("Training tokens processed (Trainer counter)", "train_num_tokens"),
        ("Training samples/s", "train_train_samples_per_second"),
        ("Optimizer steps/s", "train_train_steps_per_second"),
        ("Training DPO preference accuracy", "train_rewards/accuracies"),
        ("Final DPO preference accuracy", "final_eval_rewards/accuracies"),
        ("Final DPO reward margin", "final_eval_rewards/margins"),
    ]:
        if key in metrics:
            rows.append((label, metrics[key]))
    for key, value in metrics.get("last_train_log", {}).items():
        if key in {"loss", "grad_norm", "learning_rate", "entropy", "mean_token_accuracy"}:
            rows.append((f"Last training log: {key}", value))
    table(lines, rows)
    lines += ["## GPU VRAM", "", *memory_lines(metrics.get("gpu_memory", {})), ""]
    lines += ["## Hardware and model", ""]
    table(lines, list(hardware.items()) + list(manifest.get("model", {}).items()))
    lines += ["## Data and provenance", ""]
    table(lines, list(manifest.get("dataset", {}).items()) +
          [(f"validation {k}", v) for k, v in manifest.get("validation_dataset", {}).items()])
    lines += ["## Effective training settings", ""]
    table(lines, list(manifest.get("training_arguments", {}).items()))
    lines += ["## Requested training arguments (including defaults)", ""]
    table(lines, sorted(cli_arguments.items()))
    epochs = metrics.get("epoch_evaluations", [])
    if epochs:
        lines += ["## Per-epoch validation", "",
                  "| Epoch | Step | Loss | Token accuracy | Entropy |",
                  "| ---: | ---: | ---: | ---: | ---: |"]
        for row in epochs:
            lines.append("| " + " | ".join(display(row.get(k)) for k in
                         ("epoch", "step", "eval_loss", "eval_mean_token_accuracy", "eval_entropy")) + " |")
        lines.append("")
    lines += ["## All scalar trainer metrics", ""]
    table(lines, [(k, v) for k, v in sorted(metrics.items()) if not isinstance(v, (dict, list, tuple))])
    lines += ["## Library versions", ""]
    table(lines, list(manifest.get("library_versions", {}).items()))
    return "\n".join(lines).rstrip() + "\n"


# Write the report once, display its contents, and preserve earlier reports.
def write_stage_report(path: Path, **kwargs: Any) -> Path:
    """Save the same Markdown that is displayed in the terminal; never overwrite."""
    report = render_stage_report(**kwargs)
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("x", encoding="utf-8", newline="\n") as handle:
        handle.write(report)
    try:
        print("\n" + report, flush=True)
        print(f"Training report: {path}", flush=True)
    except UnicodeEncodeError:
        # Windows legacy consoles may not encode a path or model label; the
        # saved UTF-8 report is authoritative.
        encoding = sys.stdout.encoding or "utf-8"
        safe = ("\n" + report + f"\nTraining report: {path}").encode(
            encoding, errors="backslashreplace").decode(encoding)
        print(safe, flush=True)
    return path


# Record operating system, processor and Python version to contextualize performance measurements.
def host_info() -> dict[str, Any]:
    return {"OS": platform.platform(), "CPU": platform.processor() or platform.machine(),
            "Python": platform.python_version()}
