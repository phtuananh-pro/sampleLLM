"""Immutable adapter packaging and private Hub asset verification."""
from __future__ import annotations

import hashlib
import json
import os
from pathlib import Path
import re
import shutil
import tempfile

ROOT = Path(__file__).resolve().parents[1]
BASE = "Qwen/Qwen3.5-2B-Base"
CHECKPOINT = ROOT / "trained_models/03_dpo"
FILES = ("adapter_config.json", "adapter_model.safetensors", "chat_template.jinja",
         "tokenizer.json", "tokenizer_config.json", "stage_manifest.json")
FINGERPRINT = "9b7009ec541b76d27ebfc2b6c642b762b0d97173599251fd7eb0ddf2bbd3ed92"


def digest(path):
    with Path(path).open("rb") as f:
        return hashlib.file_digest(f, "sha256").hexdigest()


def read(path):
    return json.loads(Path(path).read_text(encoding="utf-8"))


def check_revision(value):
    if not isinstance(value, str) or not re.fullmatch(r"[0-9a-f]{40}", value):
        raise ValueError("An exact, verified base commit SHA is required")
    return value


def base_revision(manifest_path):
    base = read(manifest_path)
    if base.get("stage") != "pretrained" or base.get("source_model_id") != BASE:
        raise ValueError("Expected the original Qwen3.5-2B-Base manifest")
    if base.get("tokenizer", {}).get("fingerprint") != FINGERPRINT:
        raise ValueError("Base tokenizer does not match the released DPO tokenizer")
    return check_revision(base.get("source_revision"))


def check_adapter(directory):
    stage = read(directory / "stage_manifest.json")
    config = read(directory / "adapter_config.json")
    if (stage.get("stage") != "dpo"
            or len(stage.get("dataset", {}).get("countries", [])) != 194
            or stage.get("tokenizer", {}).get("fingerprint") != FINGERPRINT
            or stage.get("model", {}).get("model_type") != "qwen3_5_text"
            or stage["model"].get("hidden_size") != 2048
            or config.get("peft_type") != "LORA" or config.get("r") != 16):
        raise ValueError("Expected the released all-country cumulative DPO adapter")


def verify(directory):
    directory = Path(directory)
    receipt = read(directory / "release.json")
    if receipt.get("base_model") != BASE or receipt.get("tokenizer_fingerprint") != FINGERPRINT:
        raise ValueError("Unexpected release identity")
    check_revision(receipt.get("base_revision"))
    if set(receipt["files"]) != set(FILES):
        raise ValueError("Unexpected asset manifest")
    for name in FILES:
        path = directory / name
        if not path.is_file() or digest(path) != receipt["files"][name]:
            raise ValueError(f"Asset checksum mismatch: {name}")
    check_adapter(directory)
    return receipt


def package(destination, manifest_path):
    revision = base_revision(manifest_path)
    check_adapter(CHECKPOINT)
    destination = Path(destination)
    if destination.exists():
        raise FileExistsError(destination)
    destination.parent.mkdir(parents=True, exist_ok=True)
    stage = Path(tempfile.mkdtemp(prefix=".geography-", dir=destination.parent))
    try:
        for name in FILES:
            shutil.copyfile(CHECKPOINT / name, stage / name)
        receipt = {"base_model": BASE, "base_revision": revision,
                   "tokenizer_fingerprint": FINGERPRINT,
                   "files": {name: digest(stage / name) for name in FILES}}
        (stage / "release.json").write_text(json.dumps(receipt, indent=2) + "\n", encoding="utf-8")
        verify(stage)
        if destination.exists():
            raise FileExistsError(destination)
        stage.rename(destination)
    finally:
        if stage.exists():
            shutil.rmtree(stage)
    return destination


def resolve(on_space):
    if not on_space:
        directory = Path(os.environ.get("GEO_ASSET_DIR", str(ROOT / "deployment/artifacts/beta-001"))).resolve()
        return directory, verify(directory)
    from huggingface_hub import hf_hub_download
    repo = os.environ["GEO_ASSET_REPO"]
    revision = check_revision(os.environ["GEO_ASSET_REVISION"])
    expected = os.environ["GEO_RECEIPT_SHA256"]
    token = os.environ.get("HF_TOKEN") or False

    def download(name):
        return Path(hf_hub_download(repo, name, revision=revision, token=token, repo_type="model"))

    root = Path(tempfile.mkdtemp(prefix="geography-assets-"))
    try:
        receipt = download("release.json")
        if digest(receipt) != expected:
            raise ValueError("Unexpected release receipt")
        shutil.copyfile(receipt, root / "release.json")
        for name in FILES:
            shutil.copyfile(download(name), root / name)
        if digest(root / "release.json") != expected:
            raise ValueError("Release receipt changed")
        return root, verify(root)
    except Exception:
        shutil.rmtree(root)
        raise
