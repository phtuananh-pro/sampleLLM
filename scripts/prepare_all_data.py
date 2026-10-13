#!/usr/bin/env python3
"""Secondary convenience orchestrator for all three full data stages."""
from __future__ import annotations
import argparse
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

def main() -> None:
    parser = argparse.ArgumentParser(description="Prepare all stage mixtures from guide/dataset and public sources")
    parser.add_argument("--profile", choices=["full", "test"], default="full")
    parser.add_argument("--force", action="store_true")
    args = parser.parse_args()
    extra = ["--profile", args.profile]
    if args.force:
        extra.append("--force")
    for script in ("prepare_base_data.py", "prepare_sft_data.py", "prepare_dpo_data.py"):
        subprocess.run([sys.executable, str(ROOT / "scripts" / script), *extra], cwd=ROOT, check=True)

if __name__ == "__main__":
    main()
