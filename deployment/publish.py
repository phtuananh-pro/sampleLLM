"""Deploy only approved code and DPO assets to Hugging Face ZeroGPU."""
from __future__ import annotations

import argparse
from getpass import getpass
from pathlib import Path
import shutil
import tempfile

from huggingface_hub import HfApi, SpaceHardware

from deployment.assets import ROOT, FILES, verify, digest

RUNTIME = ("__init__.py", "infer.py", "model.py", "chat_template.py",
           "checkpoint_info.py", "checkpoint_manifest.py")


def build_bundle(destination):
    destination = Path(destination)
    destination.mkdir(parents=True, exist_ok=False)
    for name in ("README.md", "requirements.txt"):
        shutil.copyfile(ROOT / "deployment/space" / name, destination / name)
    shutil.copyfile(ROOT / "deployment/app.py", destination / "app.py")
    for folder, names in (("src", RUNTIME), ("deployment", ("__init__.py", "assets.py"))):
        (destination / folder).mkdir()
        for name in names:
            shutil.copyfile(ROOT / folder / name, destination / folder / name)
    for name in ("LICENSE", "THIRD_PARTY_LICENSES.md"):
        shutil.copyfile(ROOT / name, destination / name)
    return destination


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--space", required=True, help="namespace/Space")
    parser.add_argument("--asset-repo", help="namespace/private-model-repository")
    parser.add_argument("--assets", type=Path)
    parser.add_argument("--code-only", action="store_true")
    args = parser.parse_args()
    if args.code_only:
        if args.assets or args.asset_repo:
            parser.error("--code-only cannot be combined with asset arguments")
    elif not args.asset_repo or not args.assets:
        parser.error("--assets and --asset-repo are required for initial deployment")

    api = HfApi()
    space = api.repo_info(args.space, repo_type="space")
    if not space.private:
        raise RuntimeError("Initial testing requires a private Space")
    runtime = api.get_space_runtime(args.space)
    if (runtime.requested_hardware or runtime.hardware) != SpaceHardware.ZERO_A10G:
        raise RuntimeError("Select ZeroGPU in Space settings")
    if input(f"Deploy to private Space {args.space}? [y/N] ").strip().lower() != "y":
        return

    with tempfile.TemporaryDirectory(prefix="geography-space-") as tmp:
        bundle = build_bundle(Path(tmp) / "bundle")
        if not args.code_only:
            assets = args.assets.resolve()
            receipt = verify(assets)
            receipt_hash = digest(assets / "release.json")
            api.create_repo(args.asset_repo, repo_type="model", private=True, exist_ok=True)
            if not api.repo_info(args.asset_repo, repo_type="model").private:
                raise RuntimeError("Refusing to upload to a public asset repository")
            commit = api.upload_folder(
                repo_id=args.asset_repo, repo_type="model", folder_path=assets,
                allow_patterns=[*FILES, "release.json"],
                commit_message="Pin released geography DPO adapter",
            )
            print(f"Asset revision: {commit.oid}")
            print(f"Pinned base: {receipt['base_model']}@{receipt['base_revision']}")
            print("Create a fine-grained read-only token for the new private asset repo.")
            token = getpass("Space read-only token: ").strip()
            if not token:
                raise RuntimeError("Read-only token required")
            reader = HfApi(token=token)
            remote = reader.repo_info(args.asset_repo, repo_type="model", revision=commit.oid)
            if not remote.private or remote.sha != commit.oid:
                raise RuntimeError("Cannot read the approved private revision")
            api.add_space_secret(args.space, "HF_TOKEN", token)
            for key, value in {
                "GEO_ASSET_REPO": args.asset_repo,
                "GEO_ASSET_REVISION": commit.oid,
                "GEO_RECEIPT_SHA256": receipt_hash,
            }.items():
                api.add_space_variable(args.space, key, value)
            print(f"Release receipt SHA-256: {receipt_hash}")
        commit = api.upload_folder(repo_id=args.space, repo_type="space",
                                   folder_path=bundle, commit_message="Deploy geography chatbot")
    print(f"Space revision: {commit.oid}")
    print(f"Open https://huggingface.co/spaces/{args.space}")


if __name__ == "__main__":
    main()
