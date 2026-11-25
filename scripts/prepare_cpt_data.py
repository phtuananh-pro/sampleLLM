#!/usr/bin/env python3
"""Prepare the CPT corpus from the already committed Wikipedia knowledge base."""
from __future__ import annotations
import argparse,subprocess,sys
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
def main():
    ap=argparse.ArgumentParser()
    ap.add_argument("--profile",choices=["test","full"],default="full")
    ap.add_argument("--seed",type=int,default=42)
    ap.add_argument("--countries",nargs="+",choices=("FR","VN","US"),default=["FR","VN","US"])
    ap.add_argument("--force",action="store_true")
    a=ap.parse_args()
    options=["--profile",a.profile,"--seed",str(a.seed)]
    for script,rest in (("build_wikipedia_datasets.py",["--stage","cpt",*options,"--countries",*a.countries]),("build_cpt_corpus.py",options),("validate_datasets.py",["cpt","--countries",*a.countries])):
        subprocess.run([sys.executable,str(ROOT/"scripts"/script),*rest],cwd=ROOT,check=True)
if __name__=="__main__":
    main()
