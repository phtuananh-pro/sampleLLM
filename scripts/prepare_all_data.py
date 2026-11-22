#!/usr/bin/env python3
"""Validate and prepare previously generated geography training-stage data."""
from __future__ import annotations
import argparse
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--profile", choices=["full", "test"], default="full")
    ap.add_argument("--force", action="store_true")
    args = ap.parse_args()
    extra = ["--profile", args.profile] + (["--force"] if args.force else [])
    for script in ("prepare_base_data.py", "prepare_sft_data.py", "prepare_dpo_data.py"):
        subprocess.run([sys.executable, str(ROOT / "scripts" / script), *extra], cwd=ROOT, check=True)

if __name__ == "__main__":
    main()
