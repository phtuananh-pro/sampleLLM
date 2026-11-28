#!/usr/bin/env python3
"""Download and pin a supported Qwen3.5 Base checkpoint once.

Model weights are stored locally under checkpoints/00_pretrained/, Git-ignored.
Only a real upstream commit SHA is recorded; the downloaded model is NEVER
created from random initialization or an instruct-tuned checkpoint.
"""
from __future__ import annotations
import argparse
from pathlib import Path
from huggingface_hub import model_info, snapshot_download
from transformers import AutoConfig, AutoTokenizer
from .checkpoint_manifest import write_pretrained_manifest, read_manifest

from .model import MODEL_ID, MODEL_IDS
DEFAULT_OUTPUT=Path("checkpoints/00_pretrained")


# FMg V.1, V.5, V.9: resolve and pin the supported Qwen Base revision, download its artifacts and record provenance; reuse an existing compatible base instead of downloading it again.
def download(model_id: str = MODEL_ID, output: str | Path = DEFAULT_OUTPUT, revision: str = "main") -> Path:
    if model_id not in MODEL_IDS.values():
        raise ValueError(f"Unsupported pretrained model: {model_id}")
    destination=Path(output)
    if (destination/"stage_manifest.json").is_file():
        manifest=read_manifest(destination)
        if manifest.get("stage")!="pretrained" or manifest.get("source_model_id")!=model_id:
            raise ValueError(f"Unexpected existing checkpoint: {destination}")
        if revision not in ("main",manifest["source_revision"]):
            raise ValueError("Requested revision differs from the cached source revision")
        print(f"Reusing pretrained {model_id}@{manifest['source_revision']} at {destination}")
        return destination
    if destination.exists():
        raise FileExistsError(
            f"Refusing to overwrite incomplete/preexisting download directory: {destination}. "
            "Inspect and remove it intentionally before retrying."
        )
    upstream=model_info(model_id,revision=revision)
    actual_sha=upstream.sha
    if not actual_sha:
        raise ValueError("Hugging Face did not return an immutable revision SHA")
    snapshot_download(
        repo_id=model_id,revision=actual_sha,local_dir=destination,
        allow_patterns=["*.json","*.safetensors","*.model","*.txt","*.jinja","*.tiktoken"],
    )
    tokenizer=AutoTokenizer.from_pretrained(destination,local_files_only=True)
    config=AutoConfig.from_pretrained(destination,local_files_only=True)
    write_pretrained_manifest(destination,model_id=model_id,revision=actual_sha,tokenizer=tokenizer,config=config)
    print(f"Pinned {model_id}@{actual_sha} at {destination}")
    return destination


# Expose the model-size, upstream revision and destination options for retrieving the base model.
def main() -> None:
    ap=argparse.ArgumentParser(description="Fetch and pin a Qwen3.5 Base model")
    ap.add_argument("--model", choices=tuple(MODEL_IDS), default="2B", help="Qwen3.5 Base size (default: 2B)")
    ap.add_argument("--revision",default="main",help="Hub branch/tag or immutable commit SHA")
    ap.add_argument("--output",default=str(DEFAULT_OUTPUT))
    a=ap.parse_args()
    download(model_id=MODEL_IDS[a.model],output=a.output,revision=a.revision)


if __name__=="__main__":
    main()
