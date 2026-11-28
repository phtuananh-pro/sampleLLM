#!/usr/bin/env python3
"""Stage orchestrator: pretrained Qwen -> CPT -> SFT -> DPO.

Download and dataset preparation are idempotent. No checkpoint is silently
overwritten; separate adapter directories make every stage independently
inspectable. Report includes hardware, commands, timing and real metrics.
"""
from __future__ import annotations

import argparse
import datetime as dt
import json
import os
import platform
import subprocess
import sys
import time
from pathlib import Path

ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT))
from scripts.world_datasets import resolve_countries
SEQUENCES={
    "all":("cpt","sft","dpo"),
    "cpt":("cpt",),
    "cpt+sft":("cpt","sft"),
    "sft":("sft",),
    "sft+dpo":("sft","dpo"),
    "dpo":("dpo",),
}
STAGE_OUTPUTS={"cpt":ROOT/"checkpoints/01_cpt",
               "sft":ROOT/"checkpoints/02_sft",
               "dpo":ROOT/"checkpoints/03_dpo"}


# Format an elapsed duration as hours, minutes and seconds for the run report.
def elapsed(seconds:float)->str:
    seconds=max(0,int(seconds))
    h,rem=divmod(seconds,3600)
    m,s=divmod(rem,60)
    return f"{h:02d}:{m:02d}:{s:02d}"


# Identify the CPU, available CUDA devices and Python version for reproducibility of runtime measurements.
def hardware()->dict:
    try:
        import torch
        gpu = "; ".join(torch.cuda.get_device_name(i) for i in range(torch.cuda.device_count())) if torch.cuda.is_available() else "CPU"
    except Exception:
        gpu="not available"
    return {"cpu":platform.processor() or platform.machine(),"gpu":gpu,"python":sys.version.split()[0]}


# Execute a pipeline stage in a child process using the active Python interpreter and record the command in the run report.
def run_command(args:list[str],commands:list[str]) -> None:
    cmd=[sys.executable,*args]
    commands.append(subprocess.list2cmdline(cmd) if os.name=="nt" else " ".join(cmd))
    print("+",commands[-1],flush=True)
    subprocess.run(cmd,cwd=ROOT,check=True)


# FMg V.1, V.7: record the selected stages, hardware, commands, elapsed times and success or failure of the pipeline.
def write_report(
    started:dt.datetime,seconds:float,chosen:tuple[str,...],
    records:list[dict],commands:list[str],status:str,error:str|None=None
)->Path:
    out=ROOT/"reports"
    out.mkdir(parents=True,exist_ok=True)
    filename=out/f"run_pipeline_{started.strftime('%Y-%m-%d_%H-%M-%S')}.md"
    if filename.exists():
        n=2
        while (out/f"run_pipeline_{started.strftime('%Y-%m-%d_%H-%M-%S')}_{n}.md").exists():
            n+=1
        filename=out/f"run_pipeline_{started.strftime('%Y-%m-%d_%H-%M-%S')}_{n}.md"
    lines=[
        "# sampleLLM training report","",
        f"- Start: {started.isoformat(timespec='seconds')}",
        f"- Status: **{status}**",
        f"- Total elapsed: {elapsed(seconds)}",
        f"- Stages: {' → '.join(('pretrained',*chosen))}","",
        "## Hardware","",
    ]
    lines += [f"- {k}: {v}" for k,v in hardware().items()]
    lines += ["","## Stage checkpoints and metrics",""]
    for item in records:
        m=item.get("manifest",{})
        metrics=m.get("metrics",{})
        lines += [f"### {item['stage'].upper()}",
                  f"- Status: {item['status']}",
                  f"- Checkpoint: {item['output']}",
                  f"- Elapsed: {elapsed(item['seconds'])}",
                  f"- Trained steps: {m.get('training_steps', 'unknown')}",
                  f"- Training examples: {m.get('training_examples', 'unknown')}",
                  f"- Validation examples: {m.get('validation_examples', 'unknown')}",
                  f"- Model: {json.dumps(m.get('model',{}),ensure_ascii=False)}",
                  f"- Metrics: {json.dumps(metrics,ensure_ascii=False)}",""]
        if metrics.get("stage_report"):
            report_path=Path(metrics["stage_report"])
            lines += [f"- Detailed stage report: [{report_path.name}]({report_path.name})"]
        for gpu in metrics.get("gpu_memory",{}).get("devices",[]):
            if "peak_allocated_bytes" in gpu and "peak_reserved_bytes" in gpu:
                lines += [f"- CUDA {gpu['index']} peak allocated/reserved: "
                          f"{gpu['peak_allocated_bytes'] / 1024**2:.2f} / "
                          f"{gpu['peak_reserved_bytes'] / 1024**2:.2f} MiB (PyTorch allocator)"]
        lines.append("")
    lines += ["## Commands",""] + [f"- `{x}`" for x in commands]
    if error:
        lines += ["",f"Error: `{error}`"]
    filename.write_text("\n".join(lines)+"\n",encoding="utf-8")
    print("Pipeline report:",filename,flush=True)
    return filename


# FMg V.1, V.5 (checkpoint graph): reject output conflicts before starting training; only explicitly selected stages may be overwritten.
def preflight_outputs(stages: tuple[str, ...], *, overwrite: bool = False) -> None:
    """Refuse conflicts BEFORE training any selected stage.

    Overwrite is scoped to chosen stages; existing earlier checkpoints
    are reused as parents in downstream-only runs.
    """
    for stage in stages:
        output = STAGE_OUTPUTS[stage]
        if output.exists() and not overwrite:
            raise FileExistsError(
                f"Checkpoint already exists: {output}. "
                "Use --overwrite-checkpoints to archive and replace checkpoints "
                "in the selected --stages range, or choose only missing stages."
            )
        if output.exists() and (not output.is_dir() or output.is_symlink()):
            raise ValueError(f"Cannot replace non-directory/symlink checkpoint: {output}")


# Expose model, stage, country, dataset profile and training recipe choices through one reproducible CLI.
def build_parser()->argparse.ArgumentParser:
    ap=argparse.ArgumentParser(description="Qwen3.5 pretrained -> CPT -> SFT -> DPO")
    ap.add_argument("--stages",choices=tuple(SEQUENCES),default="all")
    ap.add_argument("--model",choices=["0.8B","2B"],default="2B",help="Qwen3.5 Base size; must match any cached base")
    ap.add_argument("--profile",choices=["test","full"],default="test")
    ap.add_argument("--countries",nargs="+",default=["FR","VN","US"],
                    help="ISO country codes or all, used by every prepared dataset")
    ap.add_argument("--device",choices=["auto","cuda","cpu"],default="auto")
    ap.add_argument("--max-steps",type=int,help="optional per-stage optimizer-step cap, e.g. 3 for pilot")
    ap.add_argument("--sft-epochs",type=float,default=1.0,help="number of SFT epochs; CPT and DPO unchanged")
    ap.add_argument("--sft-learning-rate",type=float,help="override only SFT learning rate")
    ap.add_argument("--sft-epoch-checkpoints",action="store_true",help="evaluate/save each SFT epoch and publish best validation-loss adapter")
    ap.add_argument("--log-steps",type=int,default=25)
    ap.add_argument("--context-length",type=int,default=512)
    ap.add_argument("--force-data",action="store_true")
    ap.add_argument("--overwrite-checkpoints",action="store_true",help="archive and replace existing checkpoints for SELECTED stages only; defaults to no overwrite")
    ap.add_argument("--skip-compare",action="store_true")
    return ap


# FMg V.1, V.5-V.7: coordinate pretrained model retrieval, data preparation, CPT/SFT/DPO checkpoint transitions and optional evaluation; report failures as well as completed stages.
def main()->None:
    args=build_parser().parse_args()
    started=dt.datetime.now().astimezone()
    ticking=time.perf_counter()
    commands=[]
    records=[]
    error=None
    selected=SEQUENCES[args.stages]
    try:
        if args.sft_epochs <= 0 or (args.sft_learning_rate is not None and args.sft_learning_rate <= 0):
            raise ValueError("SFT epochs and learning rate must be positive")
        countries=resolve_countries(args.countries)
        preflight_outputs(selected, overwrite=args.overwrite_checkpoints)
        run_command(["-m","src.download_pretrained","--model",args.model],commands)
        run_command(["scripts/prepare_data.py","--profile",args.profile,"--countries",*countries,"--context-length",str(args.context_length),*(
            ["--force"] if args.force_data else [])],commands)
        for stage in selected:
            output=STAGE_OUTPUTS[stage]
            t0=time.perf_counter()
            params=["-m","src.train","--stage",stage,
                    "--device",args.device,"--log-steps",str(args.log_steps),
                    "--context-length",str(args.context_length)]
            if stage=="sft":
                params += ["--epochs",str(args.sft_epochs)]
                if args.sft_learning_rate is not None:
                    params += ["--learning-rate",str(args.sft_learning_rate)]
                if args.sft_epoch_checkpoints:
                    params.append("--epoch-checkpoints")
            if args.max_steps is not None:
                params += ["--max-steps",str(args.max_steps)]
            if args.overwrite_checkpoints:
                params.append("--overwrite-checkpoint")
            run_command(params,commands)
            m=json.loads((output/"stage_manifest.json").read_text(encoding="utf-8"))
            records.append({"stage":stage,"status":"completed","seconds":time.perf_counter()-t0,
                            "manifest":m,"output":str(output)})
        if args.stages=="all" and not args.skip_compare:
            run_command(["-m","src.eval_geography","--device",args.device,*(["--max-prompts","3"] if args.profile=="test" else [])],commands)
    except BaseException as exc:
        error=f"{type(exc).__name__}: {exc}"
        print("Pipeline failed:",error,flush=True)
        raise
    finally:
        write_report(started,time.perf_counter()-ticking,selected,records,commands,
                     "failed" if error else "completed",error)


if __name__=="__main__":
    main()
