#!/usr/bin/env python3
"""Compatibility wrapper for the single-command dataset preparation workflow."""
from __future__ import annotations
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

if __name__ == "__main__":
    subprocess.run([sys.executable, str(ROOT / "scripts" / "prepare_data.py"), *sys.argv[1:]],
                   cwd=ROOT, check=True)
