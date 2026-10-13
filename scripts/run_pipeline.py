#!/usr/bin/env python3
"""Run selected stages of the sampleLLM training lineage.

The default is the complete Base -> SFT -> DPO experiment.  Partial modes are
useful when a preceding checkpoint already exists:

    --stages base
    --stages base+sft
    --stages sft
    --stages sft+dpo
    --stages dpo
"""

from __future__ import annotations

import argparse
import ctypes
import datetime as dt
import json
import os
import platform
import subprocess
import sys
import time
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parents[1]
SEQUENCES = {
    "all": ("base", "sft", "dpo"),
    "base": ("base",),
    "base+sft": ("base", "sft"),
    "sft": ("sft",),
    "sft+dpo": ("sft", "dpo"),
    "dpo": ("dpo",),
}

STAGE_OUTPUTS = {
    "base": ROOT / "checkpoints/01_base",
    "sft": ROOT / "checkpoints/02_sft",
    "dpo": ROOT / "checkpoints/03_dpo",
}


def _format_command(command: list[str]) -> str:
    """Render a reproducible command for Markdown on both Windows and Unix."""

    if os.name == "nt":
        return subprocess.list2cmdline(command)
    import shlex

    return shlex.join(command)


def _format_bytes(value: int | float | None) -> str:
    if value is None:
        return "unknown"
    amount = float(value)
    for unit in ("B", "KiB", "MiB", "GiB", "TiB"):
        if amount < 1024 or unit == "TiB":
            return f"{amount:.2f} {unit}"
        amount /= 1024
    return "unknown"


def _format_duration(seconds: float | None) -> str:
    if seconds is None:
        return "unknown"
    total = max(0, int(seconds))
    hours, remainder = divmod(total, 3600)
    minutes, seconds = divmod(remainder, 60)
    return f"{hours:02d}:{minutes:02d}:{seconds:02d}"


def _total_ram_bytes() -> int | None:
    """Read physical RAM without adding a dependency just for reporting."""

    try:
        if os.name == "nt":
            class MemoryStatus(ctypes.Structure):
                _fields_ = [
                    ("dwLength", ctypes.c_uint32),
                    ("dwMemoryLoad", ctypes.c_uint32),
                    ("ullTotalPhys", ctypes.c_uint64),
                    ("ullAvailPhys", ctypes.c_uint64),
                    ("ullTotalPageFile", ctypes.c_uint64),
                    ("ullAvailPageFile", ctypes.c_uint64),
                    ("ullTotalVirtual", ctypes.c_uint64),
                    ("ullAvailVirtual", ctypes.c_uint64),
                    ("ullAvailExtendedVirtual", ctypes.c_uint64),
                ]

            status = MemoryStatus()
            status.dwLength = ctypes.sizeof(MemoryStatus)
            if ctypes.windll.kernel32.GlobalMemoryStatusEx(ctypes.byref(status)):
                return int(status.ullTotalPhys)
        if sys.platform == "darwin":
            result = subprocess.run(
                ["sysctl", "-n", "hw.memsize"], capture_output=True, text=True, check=False
            )
            return int(result.stdout.strip())
        meminfo = Path("/proc/meminfo")
        if meminfo.is_file():
            for line in meminfo.read_text(encoding="utf-8").splitlines():
                if line.startswith("MemTotal:"):
                    return int(line.split()[1]) * 1024
    except (OSError, ValueError, AttributeError):
        pass
    return None


def hardware_info() -> dict[str, str]:
    """Collect a portable, best-effort snapshot of the launch machine."""

    cpu = platform.processor() or platform.uname().processor or os.environ.get("PROCESSOR_IDENTIFIER", "")
    if not cpu:
        cpu = "unknown"
    ram = _format_bytes(_total_ram_bytes())
    gpu = "none detected"
    try:
        import torch

        if torch.cuda.is_available():
            devices = [
                f"{torch.cuda.get_device_name(index)} ({_format_bytes(torch.cuda.get_device_properties(index).total_memory)})"
                for index in range(torch.cuda.device_count())
            ]
            gpu = "; ".join(devices)
        elif getattr(torch.backends, "mps", None) and torch.backends.mps.is_available():
            gpu = "Apple Metal (MPS)"
    except Exception as error:  # reporting must not prevent a training run
        gpu = f"unavailable ({type(error).__name__})"
    return {"cpu": cpu, "ram": ram, "gpu": gpu}


def _weight_bytes(checkpoint: Path) -> int:
    suffixes = {".safetensors", ".bin", ".pt", ".pth"}
    return sum(path.stat().st_size for path in checkpoint.rglob("*") if path.is_file() and path.suffix in suffixes)


def _load_stage_record(stage: str, elapsed_seconds: float, status: str = "completed", error: str | None = None) -> dict[str, Any]:
    checkpoint = STAGE_OUTPUTS[stage]
    manifest_path = checkpoint / "stage_manifest.json"
    manifest: dict[str, Any] = {}
    # A failed preflight can find an older checkpoint at the same standard
    # path.  Never present that old state as an output of the failed launch.
    if status == "completed" and manifest_path.is_file():
        try:
            manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
        except json.JSONDecodeError:
            manifest = {}
    metrics = manifest.get("metrics", {})
    return {
        "stage": stage,
        "checkpoint": checkpoint.relative_to(ROOT).as_posix(),
        "status": status,
        "elapsed_seconds": elapsed_seconds,
        "manifest": manifest,
        "metrics": metrics,
        "weight_bytes": _weight_bytes(checkpoint) if checkpoint.is_dir() else 0,
        "error": error,
    }


def write_report(
    *,
    launch_time: dt.datetime,
    elapsed_seconds: float,
    args: argparse.Namespace,
    stages: list[dict[str, Any]],
    commands: list[dict[str, Any]],
    status: str,
    error: str | None,
) -> Path:
    """Write a self-contained launch report, including partial failed runs."""

    reports = ROOT / "reports"
    reports.mkdir(parents=True, exist_ok=True)
    stamp = launch_time.strftime("%Y-%m-%d_%H-%M-%S")
    destination = reports / f"run_pipeline_{stamp}.md"
    if destination.exists():
        # A second launch in the same second must not erase the first report.
        index = 2
        while (reports / f"run_pipeline_{stamp}_{index}.md").exists():
            index += 1
        destination = reports / f"run_pipeline_{stamp}_{index}.md"

    resolved = [
        sys.executable,
        "scripts/run_pipeline.py",
        "--stages", args.stages,
        "--profile", args.profile,
        "--force-data" if args.force_data else "--no-force-data",
        "--skip-compare" if args.skip_compare else "--no-skip-compare",
    ]
    final_stage = next((item for item in reversed(stages) if item["status"] == "completed"), None)
    final_checkpoint = final_stage["checkpoint"] if final_stage else "none"
    final_weights = _format_bytes(final_stage["weight_bytes"]) if final_stage else "unknown"
    lines = [
        "# run_pipeline report",
        "",
        f"- Launch time: `{launch_time.isoformat(timespec='seconds')}`",
        f"- Status: **{status}**",
        f"- Total pipeline time: `{_format_duration(elapsed_seconds)}` ({elapsed_seconds:.2f} seconds)",
        "",
        "## Concrete command",
        "",
        "The resolved command includes every pipeline option, including options that used their defaults:",
        "",
        f"```text\n{_format_command(resolved)}\n```",
        "",
        f"Raw process command: `{_format_command([sys.executable, *sys.argv])}`",
        "",
        "## Hardware",
        "",
    ]
    hardware = hardware_info()
    lines.extend([f"- CPU: {hardware['cpu']}", f"- RAM: {hardware['ram']}", f"- GPU: {hardware['gpu']}", ""])
    lines.extend(["## Stages", "", "| Stage | Status | Main configuration | Checkpoint | Weights | Stage time | Main metrics |", "|---|---|---|---|---:|---:|---|"])
    for item in stages:
        manifest = item.get("manifest", {})
        training_arguments = manifest.get("training_arguments", {})
        configuration = {"dataset": manifest.get("dataset", {}).get("path"), **training_arguments}
        if item["stage"] == "base":
            configuration = {"model_config": "configs/tiny_llama.json", "tokenizer": "tokenizer", **configuration}
        metrics = item.get("metrics", {})
        highlights = {
            key: metrics[key]
            for key in ("train_train_runtime", "train_train_loss", "final_eval_loss", "initial_eval_loss")
            if key in metrics
        }
        if "training_steps" in manifest:
            highlights["training_steps"] = manifest["training_steps"]
        config_text = json.dumps(configuration, ensure_ascii=False, sort_keys=True)
        metric_text = json.dumps(highlights, ensure_ascii=False, sort_keys=True) if highlights else "none"
        lines.append(
            f"| `{item['stage']}` | {item['status']} | `{config_text}` | `{item['checkpoint']}` | "
            f"{_format_bytes(item['weight_bytes'])} | {_format_duration(item['elapsed_seconds'])} | `{metric_text}` |"
        )
        if item.get("error"):
            lines.extend(["", f"Error: `{item['error']}`", ""])
    lines.extend(["", "### Executed subprocesses", ""])
    if commands:
        for command in commands:
            label = f" ({command['stage']})" if command.get("stage") else ""
            lines.append(f"- `{label.strip()}`: `{_format_command(command['argv'])}`")
    else:
        lines.append("- No subprocess completed before the run stopped.")
    lines.extend([
        "",
        "## Final summary",
        "",
        f"- Used stages: `{' -> '.join(SEQUENCES[args.stages])}`",
        f"- Final trained checkpoint: `{final_checkpoint}`",
        f"- Final trained weights: `{final_weights}`",
        f"- Total pipeline runtime: `{_format_duration(elapsed_seconds)}`",
    ])
    if error:
        lines.append(f"- Failure: `{error}`")
    lines.append("")
    destination.write_text("\n".join(lines), encoding="utf-8")
    print(f"Pipeline report: {destination}", flush=True)
    return destination


def run(*args: str, command_log: list[dict[str, Any]] | None = None, command_stage: str | None = None) -> None:
    command = [sys.executable, *args]
    print("+", " ".join(command), flush=True)
    if command_log is not None:
        command_log.append({"stage": command_stage, "argv": command})
    subprocess.run(command, cwd=ROOT, check=True)


def require_missing(path: Path, label: str) -> None:
    if path.exists():
        raise SystemExit(
            f"Refusing to overwrite existing {label}: {path}. "
            "Choose another output namespace or remove it intentionally."
        )


def require_existing(path: Path, label: str) -> None:
    if not path.is_dir():
        raise SystemExit(f"Missing {label}: {path}. Run the preceding training stage first.")


def prepare(stage: str, profile: str, force_data: bool, command_log: list[dict[str, Any]] | None = None) -> None:
    arguments = [f"scripts/prepare_{stage}_data.py", "--profile", profile]
    if force_data:
        arguments.append("--force")
    run(*arguments, command_log=command_log, command_stage=stage)


def train_base(profile: str, force_data: bool, command_log: list[dict[str, Any]] | None = None) -> None:
    require_missing(ROOT / "tokenizer", "tokenizer output")
    require_missing(ROOT / "checkpoints/01_base", "Base checkpoint output")
    prepare("base", profile, force_data, command_log)
    run(
        "-m", "src.train_tokenizer",
        "--input", "data/base/train.txt",
        "--output", "tokenizer",
        "--vocab-size", "4096",
        "--model-max-length", "1024",
        command_log=command_log, command_stage="base",
    )
    run(
        "-m", "src.pretrain",
        "--config", "configs/tiny_llama.json",
        "--tokenizer", "tokenizer",
        "--train-data", "data/base/train.txt",
        "--validation-data", "data/base/validation.txt",
        "--output", "checkpoints/01_base",
        command_log=command_log, command_stage="base",
    )


def train_sft(profile: str, force_data: bool, command_log: list[dict[str, Any]] | None = None) -> None:
    require_existing(ROOT / "checkpoints/01_base", "Base checkpoint")
    require_missing(ROOT / "checkpoints/02_sft", "SFT checkpoint output")
    prepare("sft", profile, force_data, command_log)
    run(
        "-m", "src.posttrain_sft",
        "--checkpoint", "checkpoints/01_base",
        "--train-data", "data/sft/train.jsonl",
        "--validation-data", "data/sft/validation.jsonl",
        "--output", "checkpoints/02_sft",
        command_log=command_log, command_stage="sft",
    )


def train_dpo(profile: str, force_data: bool, command_log: list[dict[str, Any]] | None = None) -> None:
    require_existing(ROOT / "checkpoints/02_sft", "SFT checkpoint")
    require_missing(ROOT / "checkpoints/03_dpo", "DPO checkpoint output")
    prepare("dpo", profile, force_data, command_log)
    run(
        "-m", "src.posttrain_dpo",
        "--checkpoint", "checkpoints/02_sft",
        "--train-data", "data/dpo/train.jsonl",
        "--validation-data", "data/dpo/validation.jsonl",
        "--output", "checkpoints/03_dpo",
        command_log=command_log, command_stage="dpo",
    )


def compare_stages(command_log: list[dict[str, Any]] | None = None) -> None:
    run(
        "-m", "src.compare_stages",
        "--base", "checkpoints/01_base",
        "--sft", "checkpoints/02_sft",
        "--assistant", "checkpoints/03_dpo",
        "--eval-data", "guide/dataset/data/eval/guide_eval.jsonl",
        command_log=command_log, command_stage="compare",
    )


def main() -> None:
    launch_time = dt.datetime.now().astimezone()
    started_at = time.perf_counter()
    parser = argparse.ArgumentParser(description="Run selected sampleLLM training stages")
    parser.add_argument("--stages", "--stage", dest="stages", choices=tuple(SEQUENCES), default="all")
    parser.add_argument("--profile", choices=["full", "test"], default="full")
    parser.add_argument(
        "--force-data",
        action=argparse.BooleanOptionalAction,
        default=False,
        help="rebuild public mixtures when source manifests changed",
    )
    parser.add_argument(
        "--skip-compare",
        action=argparse.BooleanOptionalAction,
        default=False,
        help="skip the three-checkpoint comparison after an all-stage run",
    )
    args = parser.parse_args()
    stages = SEQUENCES[args.stages]
    command_log: list[dict[str, Any]] = []
    stage_records: list[dict[str, Any]] = []
    failure: str | None = None
    try:
        for stage in stages:
            stage_started = time.perf_counter()
            try:
                if stage == "base":
                    train_base(args.profile, args.force_data, command_log)
                elif stage == "sft":
                    train_sft(args.profile, args.force_data, command_log)
                else:
                    train_dpo(args.profile, args.force_data, command_log)
            except BaseException as error:
                failure = f"{type(error).__name__}: {error}"
                stage_records.append(_load_stage_record(stage, time.perf_counter() - stage_started, "failed", failure))
                raise
            stage_records.append(_load_stage_record(stage, time.perf_counter() - stage_started))
        if stages == SEQUENCES["all"] and not args.skip_compare:
            compare_stages(command_log)
        print(f"Pipeline complete: {' -> '.join(stages)}")
    except BaseException as error:
        if failure is None:
            failure = f"{type(error).__name__}: {error}"
        raise
    finally:
        write_report(
            launch_time=launch_time,
            elapsed_seconds=time.perf_counter() - started_at,
            args=args,
            stages=stage_records,
            commands=command_log,
            status="failed" if failure else "completed",
            error=failure,
        )


if __name__ == "__main__":
    main()
