#!/usr/bin/env python3
"""Prepare Base data: canonical facts -> prose; FineWeb-Edu -> mixed corpus."""
from __future__ import annotations

import argparse
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))


def run(script: str, *arguments: str) -> None:
    command = [sys.executable, str(ROOT / "scripts" / script), *arguments]
    print("+", " ".join(command), flush=True)
    subprocess.run(command, cwd=ROOT, check=True)


def main() -> None:
    parser = argparse.ArgumentParser(description="Prepare and validate Base pretraining data")
    parser.add_argument("--profile", choices=["test", "full"], default="full")
    parser.add_argument("--seed", type=int, default=42)
    parser.add_argument("--geography-share", type=float, default=0.10,
                        help="target geography token fraction in the mixed train corpus (default: 0.10)")
    parser.add_argument("--force", action="store_true")
    args = parser.parse_args()

    from scripts.validate_geography_source import (
        DEFAULT_SOURCE, DEFAULT_PROVENANCE, validate_source, validate_provenance,
    )
    _, digest = validate_source(DEFAULT_SOURCE)
    validate_provenance(DEFAULT_PROVENANCE, digest)
    shared = ["--profile", args.profile, "--seed", str(args.seed)]
    force = ["--force"] if args.force else []
    run("prepare_base_public.py", *shared, *force)
    run("build_geography_prose.py", *shared, *force)
    run("build_base_dataset.py", *shared, "--geography-share", str(args.geography_share), *force)
    run("validate_datasets.py", "base")


if __name__ == "__main__":
    main()
