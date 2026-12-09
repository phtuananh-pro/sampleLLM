# Deploy the Funny Geography Chatbot

A minimal Gradio deployment on Hugging Face ZeroGPU, adapted from the FMgLLM
deployment. No training, RAG, embedding model, merging, or quantization.

## 1. Release identity

- Source repository: sampleLLM, inspected at `da310a3f623e192cb50b8ba4f22b1f1b18d7547b`.
- Actual tracked release: `trained_models/03_dpo/`.
- All 194 countries, cumulative CPT → SFT → DPO LoRA, Qwen/Qwen3.5-2B-Base.
- Base + adapter in BF16 inference, no bitsandbytes; keep the checkpoint's original tokenizer and native chat template.
- Inference matches the README's recommended CLI: independent questions, no system prompt, 100 generated tokens, greedy decoding, repetition penalty 1.0, no n-gram restriction, EOS and assistant end-of-turn stopping.
- The DPO manifest does NOT record the base commit SHA. Package using the original local pretrained manifest, not an assumed latest revision. The README mentions a prior run SHA but explicitly requires verification. A matching tokenizer alone cannot prove exact base weights.

## 2. Local validation (PowerShell, repository root)

Use the original `checkpoints/00_pretrained/stage_manifest.json` from the all-country training run.
If archived, pass its actual path using `--base-manifest`. Do not substitute a newly downloaded base manifest unless it is known to represent the original training run.

```powershell
git pull --ff-only
uv sync --project deployment --locked --python 3.12.12
uv run --project deployment --locked python -m pytest deployment/tests -q
uv run --project deployment --locked python -m deployment.package
uv run --project deployment --locked python -m deployment.package --verify deployment/artifacts/beta-001
uv run --project deployment --locked python -m deployment.app
```

Open http://127.0.0.1:7860. Ask about Vietnam, France and Brazil. Stop the
app before another GPU job. The validated local lock is committed; use it for reproducible local execution. The training dependencies remain unchanged. The
deployment candidate uses the torch 2.11 CUDA 12.8 environment used for FMgLLM
rather than the original training torch 2.15 CUDA 13.2; validate compatibility.
The local package stays ignored and is not overwritten.

## 3. Create a Space

On https://huggingface.co/new-space create:

| Setting | Value |
|---|---|
| Name | FunnyGeography |
| SDK | Gradio |
| Template | Blank |
| License | MIT (application code only) |
| Hardware | ZeroGPU |
| Visibility | Private for initial validation |
| Storage bucket | None |
| Dev Mode | Disabled |

Reuse your existing authenticated HF write token if it permits the new
repositories. Do not reuse the FMgLLM runtime token: it should be restricted to
FMgLLM assets. No credentials in Git, command arguments or chat.

## 4. Publish

```powershell
uv run --project deployment --locked hf auth login
$hfUser = Read-Host "Hugging Face username"
uv run --project deployment --locked python -m deployment.publish --assets deployment/artifacts/beta-001 --asset-repo "$hfUser/FunnyGeography-assets" --space "$hfUser/FunnyGeography"
```

The script verifies the local package, checks the private ZeroGPU Space,
uploads the DPO adapter and tokenizer to a private model repository, and pins
its revision and receipt hash. At the prompt create a separate fine-grained
read-only token scoped to FunnyGeography-assets:
https://huggingface.co/settings/tokens . Enter it at the hidden prompt.
Only the explicitly allowlisted inference modules and app are uploaded to the
Space; the training datasets, base model, SFT checkpoint and Git history are
not copied. The upstream base is downloaded directly by the app.

PEFT loads adapter safetensors on CPU before CUDA transfer, retaining the
ZeroGPU workaround proven necessary for FMgLLM. This exact BF16 model and
dependency combination still needs a real ZeroGPU test.

For subsequent code-only updates (private or public):

```powershell
uv run --project deployment --locked python -m deployment.publish --code-only --space "$hfUser/FunnyGeography"
```

## 5. Release gate

Confirm the Space starts and answers at least two consecutive questions,
reset works and independent browser sessions do not share conversation data.
Initial validation is private. The intended release is public for both repositories. The model is an educational example, not a reliable geography
reference. Preserve upstream license and attribution notices; see
[THIRD_PARTY_LICENSES.md](../THIRD_PARTY_LICENSES.md). No new training or
quality optimization is required for this deployment.

## 6. Make the existing FunnyGeography release public

The existing Space is https://huggingface.co/spaces/phtuananh-pro/FunnyGeography .
Find the exact deployed model repository in Space **Settings → Variables and
secrets → GEO_ASSET_REPO**. It may have a different name from the Space.
Use that value rather than creating a second asset repository.

From the validated local checkout (existing beta-001 package and HF write
credentials required), prepare the existing model repo for public distribution:

```powershell
git pull --ff-only
$assetRepo = Read-Host "Existing GEO_ASSET_REPO value"
uv run --project deployment --locked python -m deployment.publish --prepare-public --assets deployment/artifacts/beta-001 --asset-repo "$assetRepo" --space "phtuananh-pro/FunnyGeography"
```

This updates the existing artifact repository with a model card, Apache license
text from the pinned base, attribution, portable adapter configuration, and a
manifest with the local report path omitted. It recalculates the receipt,
pins the new commit and updates Space code to support anonymous downloads.
The weights and tokenizer bytes are unchanged. Existing secrets are retained
until visibility changes. The command does **not** make either repository
public. Older Git commits remain accessible once public; review history as
well as the latest files, and never publish a repository containing secrets.

1. Open https://huggingface.co/ followed by the asset repo ID, then its
   Settings tab. In repository visibility, select Public and confirm.
2. Open https://huggingface.co/spaces/phtuananh-pro/FunnyGeography/settings .
   Remove the Space secret HF_TOKEN only after the model is public and the
   updated code has deployed. Keep GEO_ASSET_REPO, GEO_ASSET_REVISION and
   GEO_RECEIPT_SHA256 unchanged.
3. Check startup and inference. Then in Space Settings select Public (not
   Protected) and confirm. Check the Space in a signed-out browser.
4. Revoke the old runtime token if it was dedicated to this model.

The model card describes Apache-2.0 for original adapter contributions,
upstream tokenizer licensing, and the unresolved third-party ShareAlike
qualification. Public availability does not waive those obligations.
