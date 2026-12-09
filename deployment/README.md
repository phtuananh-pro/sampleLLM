# Deploy the Funny Geography Chatbot

A minimal Gradio deployment on Hugging Face ZeroGPU, adapted from the FMgLLM
deployment. No training, RAG, embedding model, merging, or quantization.

## 1. Release identity

- Source repository: sampleLLM, inspected at `da310a3f623e192cb50b8ba4f22b1f1b18d7547b`.
- Actual tracked release: `trained_models/03_dpo/` (the main README uses the older `learned_models/` spelling).
- All 194 countries, cumulative CPT → SFT → DPO LoRA, Qwen/Qwen3.5-2B-Base.
- Base + adapter in BF16 inference, no bitsandbytes; keep the checkpoint's original tokenizer and native chat template.
- Inference matches the README's recommended CLI: independent questions, no system prompt, 100 generated tokens, greedy decoding, repetition penalty 1.0, no n-gram restriction, EOS and assistant end-of-turn stopping.
- The DPO manifest does NOT record the base commit SHA. Package using the original local pretrained manifest, not an assumed latest revision. The README mentions a prior run SHA but explicitly requires verification. A matching tokenizer alone cannot prove exact base weights.

## 2. Local validation (PowerShell, repository root)

Use the original `checkpoints/00_pretrained/stage_manifest.json` from the all-country training run.
If archived, pass its actual path using `--base-manifest`. Do not substitute a newly downloaded base manifest unless it is known to represent the original training run.

```powershell
git pull --ff-only
uv lock --project deployment --python 3.12.12
uv sync --project deployment --locked --python 3.12.12
uv run --project deployment --locked python -m pytest deployment/tests -q
uv run --project deployment --locked python -m deployment.package
uv run --project deployment --locked python -m deployment.package --verify deployment/artifacts/beta-001
uv run --project deployment --locked python -m deployment.app
```

Open http://127.0.0.1:7860. Ask about Vietnam, France and Brazil. Stop the
app before another GPU job. Commit the new `deployment/uv.lock` only after
successful resolution. The training dependencies remain unchanged. The
deployment candidate uses the torch 2.11 CUDA 12.8 environment used for FMgLLM
rather than the original training torch 2.15 CUDA 13.2; validate compatibility.
The local package stays ignored and is not overwritten.

## 3. Create a Space

On https://huggingface.co/new-space create:

| Setting | Value |
|---|---|
| Name | GeographyChatbot |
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
uv run --project deployment --locked python -m deployment.publish --assets deployment/artifacts/beta-001 --asset-repo "$hfUser/GeographyChatbot-assets" --space "$hfUser/GeographyChatbot"
```

The script verifies the local package, checks the private ZeroGPU Space,
uploads the DPO adapter and tokenizer to a private model repository, and pins
its revision and receipt hash. At the prompt create a separate fine-grained
read-only token scoped to GeographyChatbot-assets:
https://huggingface.co/settings/tokens . Enter it at the hidden prompt.
Only the explicitly allowlisted inference modules and app are uploaded to the
Space; the training datasets, base model, SFT checkpoint and Git history are
not copied. The upstream base is downloaded directly by the app.

PEFT loads adapter safetensors on CPU before CUDA transfer, retaining the
ZeroGPU workaround proven necessary for FMgLLM. This exact BF16 model and
dependency combination still needs a real ZeroGPU test.

For subsequent code-only updates (while private):

```powershell
uv run --project deployment --locked python -m deployment.publish --code-only --space "$hfUser/GeographyChatbot"
```

## 5. Release gate

Confirm the Space starts and answers at least two consecutive questions,
reset works and independent browser sessions do not share conversation data.
Keep the asset repository private. Public Space visibility is a separate
decision. The model is an educational example, not a reliable geography
reference. Preserve upstream license and attribution notices; see
[THIRD_PARTY_LICENSES.md](../THIRD_PARTY_LICENSES.md). No new training or
quality optimization is required for this deployment.
