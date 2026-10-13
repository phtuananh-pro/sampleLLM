#!/usr/bin/env python3
from __future__ import annotations
import argparse, subprocess, sys
from pathlib import Path

try:
 from guide_dataset import validate_bundle
except ModuleNotFoundError:
 from scripts.guide_dataset import validate_bundle

ROOT=Path(__file__).resolve().parents[1]
def run(script,*args):
 cmd=[sys.executable,str(ROOT/"scripts"/script),*args]; print("+", " ".join(cmd)); subprocess.run(cmd,cwd=ROOT,check=True)
def main():
 p=argparse.ArgumentParser(); p.add_argument("--profile",choices=["full","test"],default="full"); p.add_argument("--force",action="store_true"); args=p.parse_args(); profile=args.profile; force=["--force"] if args.force else []
 validate_bundle(); run("prepare_base_public.py","--profile",profile,*force); run("build_base_dataset.py","--profile",profile,*force); run("validate_datasets.py","base")
if __name__=="__main__": main()
