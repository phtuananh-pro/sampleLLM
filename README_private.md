# sampleLLM — Maintainer notes

The public [README.md](README.md) is the canonical end-to-end execution guide. Follow it from a fresh checkpoint lineage; do not reuse Qwen3-0.6B adapters with Qwen3.5-2B-Base.

## Current experiment

- Goal: a useful, factual geography chatbot with optional relevant humor; educational illustration of FMg Part V.
- Model: Qwen/Qwen3.5-2B-Base; text-only causal LM from the native multimodal checkpoint.
- Initial scope: France, full profile, seed 42; expand only after gates pass.
- Hardware: RTX 3060 12 GB. Start with BF16, context 512, batch 1, accumulation 8, rank 16 / alpha 32 / dropout 0.05. LoRA covers both full and linear attention and MLP. No quantization initially.
- Preserve the frozen backbone and native tokenizer. Adapters from old Qwen are incompatible.
- Actual loading, CUDA memory, throughput, quality and DPO compatibility still need local verification.

## Execution sequence and decision gates

Use the exact commands in the public README, in this order:

1. Archive old local checkpoints, activate working environment, run tests, download base.
2. Prepare and validate France data. Inspect the base embedding report and text completion. Fail on unresolved duplicate conversation-output rows.
3. Train CPT; inspect peak VRAM and loss. Low CPT loss is not proof of new knowledge.
4. Train the isolated one-example SFT probe, with native unweighted loss and no repeat guard. Verify complete correct answer and natural stop. Audit the actual trainer batch and boundary probabilities.
5. Train final SFT from CPT (not from the probe), select best validation-loss epoch, inspect held-out termination and factual correctness. Stop if these fail.
6. Run `python -m src.eval_factual --device cuda` before DPO. Compare all three stages on the same prompt IDs and reference targets, reviewing fact groups and answers. Do not infer factual accuracy from lexical scores or token NLL. A held-out SFT fact can still occur in CPT or pretraining. Only after factual SFT passes, review DPO pair quality, train DPO from the accepted SFT, and compare facts and humor against SFT. Stop if factual performance degrades.
7. Expand to three countries in a separate fresh lineage only after the France experiment passes.

If there is a failure, push the timestamped report(s), not the weights. Do not automatically restart a full training run. Suggested SFT budget is three epochs at 5e-5, not a validated optimum. If one-example memorization fails, analyze the actual labels, per-token logits, gradients, adapter activation and reload consistency before tuning.

## Previous experiment and cleanup

The previous Qwen3-0.6B investigation is summarized in [the case study](docs/qwen3-base-case-study.md). The complete old reports, checkpoint metadata, and code remain accessible at immutable Git commit `c6af49981755e84991f157e8468605a03dac38e9`. No Git history was rewritten. The active tree omits obsolete run artifacts; locally ignored model checkpoints must be archived manually. Do not commit archived weights (the backup name is ignored).

## Source data maintenance

Do not regenerate Wikipedia/Wikidata sources for routine runs. The source index, knowledge snapshot, canonical datasets and their provenance remain committed. The generated `data/` tree can always be rebuilt after downloading the correct tokenizer.

The current datasets are curated teaching data, not a fully independently reviewed factual/humor benchmark. Review facts, source anchors, fact-group holdout, paraphrases, and chosen/rejected factual equivalence. The committed [humor library](geography/dataset/dpo/humor/README.md) contains style references, not ready-to-train geography preferences. Do not mix them automatically.

For deliberate source refresh only, see [geography_generation/README.md](geography_generation/README.md):

```powershell
python -m pip install -r geography_generation/requirements.txt
python geography_generation/validate_geography_source.py
python geography_generation/validate_wikipedia_knowledge.py
# Refresh only when intentional:
python geography_generation/fetch_wikipedia_knowledge.py --force
python geography_generation/validate_wikipedia_knowledge.py
git diff --stat geography/knowledge
```

Preserve article attribution, revisions, hashes and CC BY-SA terms. The country index is a fixed input. Dataset-generation tools and source pilot records are retained for future curation.

## Runtime / compatibility checks

The Transformers text-model loader must extract Qwen3.5 language weights from the composite config without silently initializing missing text parameters. Manifests must record the text config's context and architecture. The new tokenizer IDs must be resolved dynamically. Native chat-template preprocessing, masking and stop IDs must be verified with the actual TRL batch. Do not assume that the old template behavior carries over.

PEFT trains only selected linear projections. The DPO trainer clones the starting SFT adapter into frozen `ref` under the pinned TRL API; the existing guards check reference initialization and frozen parameters. Check actual memory (including any reference computations) rather than assuming a 4 GB weight footprint equals training VRAM.

The Windows fallback for hybrid attention can be slower/more memory intensive than optimized Linux kernels. Avoid changing dependencies until a measured blocker warrants it. Use the same local environment for comparable reports.

Run `python -m pytest -q`. To enable tests requiring a completed lineage:

```powershell
$env:SAMPLELLM_CHECKPOINT_ROOT = "checkpoints"
python -m pytest -q
```

## Artifact handling

Keep checkpoints, generated datasets, temporary Trainer workspaces and downloaded weights out of Git. Timestamped reports are tracked when useful for investigation. Do not push full model tensors. Overwrite flags archive old outputs, but do not convert adapters across model architectures. A changed base revision requires a new lineage. Never put credentials in tracked maintainer notes.
