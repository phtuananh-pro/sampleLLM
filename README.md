# sampleLLM — Funny Geography Chatbot

A practical illustration of [Frontier Models Guide (FMg), Part V: LLMs in Reality](https://frontiermodels.guide/): adapt a pretrained foundation model into a useful geography chatbot using continued pretraining (CPT), supervised fine-tuning (SFT) and direct preference optimization (DPO).

**Model:** [Qwen3.5-2B-Base](https://huggingface.co/Qwen/Qwen3.5-2B-Base), not the instruction-tuned variant. Text-only training with BF16 LoRA, targeting an NVIDIA RTX 3060 12 GB. No RAG, external search, agent runtime or quantization initially.

```text
00_pretrained     Immutable upstream text backbone + tokenizer
      |
01_cpt            Cumulative LoRA: geography text
      |
02_sft            Cumulative LoRA: factual question -> answer
      |
03_dpo            Cumulative LoRA: prefer accurate, engaging answers
      |
                  Direct fixed-weight inference
```

Qwen3.5 combines gated linear attention and full attention. We adapt both attention types and MLP projections; the original embeddings and backbone remain frozen. The upstream checkpoint is multimodal, but this project loads its text causal LM. Qwen's model card documents pretrained control tokens intended to support LoRA without embedding fine-tuning. See [our Qwen3-0.6B investigation](docs/qwen3-base-case-study.md) for why the earlier model was retired.

**Status:** migration prepared; local CUDA training and quality validation pending. The steps below are acceptance gates, not claims of demonstrated performance.

## 1. Install and start clean

Windows PowerShell, from the repository root (Python 3.12 recommended):

```powershell
git pull
py -3.12 -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
python -c "import torch, transformers, peft, trl; print(torch.__version__, transformers.__version__, peft.__version__, trl.__version__); print(torch.cuda.is_available()); print(torch.cuda.is_bf16_supported() if torch.cuda.is_available() else 'CPU')"
python -m pytest -q
```

If you already have a working compatible virtual environment, activate it instead of recreating it. On Linux use `python3.12 -m venv .venv` and `source .venv/bin/activate`. The pinned CUDA wheels require a compatible NVIDIA driver. Some integration tests skip until trained checkpoints exist.

**Migration only:** preserve previous local checkpoints in a separate directory before downloading the new model. Old adapters and tokenizer IDs are incompatible. Do not use `--overwrite-checkpoint` to convert old models.

```powershell
if (Test-Path checkpoints) {
    Move-Item checkpoints ("checkpoints-qwen3-0.6b-" + (Get-Date -Format yyyyMMdd-HHmmss))
}
```

Keep the backup outside version control (or move it outside this repository). The local data directory can be regenerated from committed sources; do not delete the source datasets. No need to download Wikipedia.

## 2. Download pretrained model, then prepare data

```powershell
python -m src.download_pretrained
python scripts/prepare_data.py --profile full --countries FR --seed 42
python scripts/validate_datasets.py all --countries FR
```

Download resolves and records the exact upstream revision in `checkpoints/00_pretrained/stage_manifest.json`. It refuses an incompatible existing pretrained checkpoint. The dataset validator requires the downloaded tokenizer, hence the ordering above.

Start with France only to isolate learning behavior before expanding to Vietnam and the USA. The committed France pilot has 1,240 SFT training and 85 validation examples, 243/17 DPO pairs, and 16 held-out prompts. The underlying facts can overlap between splits; held-out questions do not establish unseen-fact generalization. The `test` profile is a mechanics check, not a quality benchmark.

| Generated path | Objective |
|---|---|
| `data/cpt/train.txt`, `validation.txt` | Geography next-token prediction |
| `data/sft/train.jsonl`, `validation.jsonl` | Grounded factual assistant responses |
| `data/dpo/train.jsonl`, `validation.jsonl` | Chosen/rejected preferences |
| `data/eval/geography_eval.jsonl` | Held-out question evaluation |

For three countries, rerun preparation with `--countries FR VN US` and use a fresh checkpoint lineage. Do not mix country scopes between stages accidentally. The 194-country source snapshot and curated datasets remain committed.

## 3. Preflight: inspect pretrained embeddings and train CPT

```powershell
python -m src.debug_embeddings
python -m src.infer --checkpoint checkpoints/00_pretrained --device cuda --mode completion --prompt "France is a country in" --max-new-tokens 40 --no-repeat-ngram-size 0
python -m src.train --stage cpt --device cuda --context-length 512 --batch-size 1 --gradient-accumulation-steps 8 --log-steps 1
```

Inspect the embedding report: conversational output tokens should not share identical rows with other tokens. If they do, stop and investigate. The first CPT run is also a hardware pilot; inspect the reported peak allocated/reserved CUDA memory. France CPT is small. If memory is insufficient, first retry with `--context-length 256` (ensure all supervised examples fit before using that setting for SFT). The hybrid linear-attention fallback may be slower on Windows without optional optimized kernels. Do not install extra CUDA extensions unless necessary.

## 4. SFT single-example acceptance test

Use one actual training example for both training and evaluation. This tests memorization and termination, not generalization. The probe must not become the parent of the final SFT run.

```powershell
python -m src.train --stage sft --checkpoint checkpoints/01_cpt --output checkpoints/02_sft_probe --train-data data/sft/train.jsonl --validation-data data/sft/train.jsonl --max-train-examples 1 --max-eval-examples 1 --max-steps 100 --learning-rate 5e-5 --device cuda --batch-size 1 --gradient-accumulation-steps 1 --context-length 512 --log-steps 10
python -m src.eval_termination --checkpoint checkpoints/02_sft_probe --validation-data data/sft/train.jsonl --max-examples 1 --device cuda --max-new-tokens 128
python -m src.debug_sft --checkpoints checkpoints/00_pretrained checkpoints/01_cpt checkpoints/02_sft_probe --device cuda --audit-trainer --trainer-checkpoint checkpoints/02_sft_probe
```

Require correct answer initiation, exact reference content, natural termination and high teacher-forced EOT probability. Review actual generated text (not just loss). The report compares token IDs, probabilities, raw outputs and actual TRL labels. A rank of 1 can be shared by tied logits; check probability and actual emitted token too. Do not continue if the probe fails; investigate before increasing training time. All current stages use the official tokenizer/chat template. The diagnostic also compares a prefilled non-thinking prompt.

## 5. Train final SFT checkpoint

Only after the probe succeeds, train from the original CPT adapter, not from the memorization probe.

```powershell
python -m src.train --stage sft --device cuda --epochs 3 --epoch-checkpoints --learning-rate 5e-5 --context-length 512 --batch-size 1 --gradient-accumulation-steps 8
python -m src.eval_termination --checkpoint checkpoints/02_sft --validation-data data/sft/validation.jsonl --device cuda --max-new-tokens 128
python -m src.infer --checkpoint checkpoints/02_sft --device cuda --system= --no-repeat-ngram-size 0
```

The trainer evaluates each epoch and publishes the lowest validation-loss adapter. Three epochs is an initial budget, not an optimized hyperparameter. Inspect held-out answers and actual termination; target at least 95% natural termination on validation, with no systematic garbage or repetition and strong factual accuracy. Compare before and after CPT/SFT on the same question and format when diagnosing training effects. Do not use a repetition guard to hide model failures.

Example questions: What is the capital of France? Which countries border France to the southeast? What was the French Revolution?

### Controlled factual evaluation before DPO

```powershell
python -m src.eval_factual --device cuda
```

This read-only diagnostic evaluates Base, CPT and SFT with exactly the same native chat token IDs, greedy decoding, reference completion and stop criteria. DPO is not required. It checks the training file hash against the SFT manifest and groups validation variants by their curated fact IDs. Compare teacher-forced reference-token NLL (excluding EOT and trailing template tokens), EOT probability, generated answers and human factual judgments. Lower reference NLL does not necessarily mean a more factual answer; a Base model's native-chat output also depends on instruction following. The timestamped directory contains `summary.md`, `report.json` and `human_review.csv`. Review factual accuracy on each stage before deciding whether CPT, SFT data or training settings need revision. Push these reports before retraining.

## 6. DPO (only after factual SFT passes)

```powershell
python -m src.train --stage dpo --device cuda --epochs 1 --learning-rate 5e-6 --beta 0.1 --context-length 512 --batch-size 1 --gradient-accumulation-steps 8
python -m src.infer --checkpoint checkpoints/03_dpo --device cuda --system= --no-repeat-ngram-size 0
python -m src.eval_geography --device cuda --output reports/geography_eval_qwen35
```

DPO compares a trainable policy against a frozen SFT reference adapter on the same backbone; it must not sacrifice factual accuracy for style. Existing France DPO pairs are an older/smaller curated set than SFT v3; review their factual equivalence and humor before training. The full evaluator compares pretrained, CPT, SFT and DPO, measures lexical overlap and preference margins, and exports a human review CSV. Lexical metrics are not truth or humor judgments.

## 7. Inference and repeatable experiments

```powershell
python -m src.infer --checkpoint checkpoints/00_pretrained --mode completion --prompt "France is a country" --device cuda
python -m src.infer --checkpoint checkpoints/01_cpt --mode completion --prompt "France is a country" --device cuda
python -m src.infer --checkpoint checkpoints/02_sft --prompt "What is the capital of France?" --system= --no-repeat-ngram-size 0 --device cuda
python -m src.compare_stages --max-prompts 10 --device cuda
```

Omit `--prompt` for interactive inference. Auto mode uses plain text for pretrained/CPT and native chat formatting for SFT/DPO. The optional system prompt changes the input distribution; `--system=` matches user-only examples. Default interactive turns are independent.

After the individual gates pass, the orchestrator can run a selected stage or the whole lifecycle. It prepares data automatically and reuses the pinned base. For example, on a fresh lineage:

```powershell
python scripts/run_pipeline.py --stages cpt+sft --profile full --countries FR --device cuda --sft-epochs 3 --sft-epoch-checkpoints --skip-compare
```

Do not run the full pipeline blindly. Use `--overwrite-checkpoint` (single stage) or `--overwrite-checkpoints` (selected pipeline stages) only intentionally; old outputs are archived after new output validation. A new upstream model requires a fresh lineage, not an overwrite.

## 8. Configuration and artifacts

| Command | Important options |
|---|---|
| `src.download_pretrained` | `--revision`, `--output` |
| `scripts/prepare_data.py` | `--profile test/full`, `--countries FR VN US`, `--seed 42` |
| `src.train` | `--stage cpt/sft/dpo`, `--checkpoint`, `--output`, `--train-data`, `--validation-data` |
| Optimization | `--epochs`, `--max-steps`, `--learning-rate` (CPT 1e-4, SFT 5e-5, DPO 5e-6), `--weight-decay 0.01` |
| Memory | `--device auto/cuda/cpu`, `--context-length 512`, `--batch-size 1`, `--gradient-accumulation-steps 8` |
| LoRA | CPT: `--lora-rank 16`, `--lora-alpha 32`, `--lora-dropout 0.05`; SFT/DPO inherit layout |
| SFT | `--epoch-checkpoints`, `--continue-sft` (new optimizer), `--termination-loss-weight 1.0` (native TRL loss) |
| Inference | `--mode`, `--prompt`, `--system`, `--max-new-tokens`, `--temperature`, `--no-repeat-ngram-size`, `--show-context-text` |
| Diagnostics | `src.debug_embeddings`, `src.debug_sft`, `src.eval_termination`, `src.eval_geography` |

Use `--help` for exact defaults. Each training stage records timestamped progress, elapsed time, loss, metrics and peak CUDA allocator memory in `reports/train_*.md`. Checkpoint manifests include model/tokenizer identity, dataset hash, stage ancestry, training arguments and library versions. Model weights and generated datasets are Git-ignored. A single adapter is independently loadable with its pinned base; do not mix adapters from different base revisions.

## 9. Relationship to FMg

| FMg Part V | Implementation |
|---|---|
| V.2–V.4: data collection, cleaning and mixtures | `geography/`, `scripts/prepare_data.py` |
| V.5: continued pretraining | `01_cpt`, causal next-token training |
| V.6: post-training | `02_sft`, assistant-completion loss; `03_dpo`, reference-relative preference loss |
| V.6: PEFT / LoRA | `src/model.py`, low-rank weight updates |
| V.7: evaluation | termination, factual accuracy and preference diagnostics |
| V.8–V.9: inference and artifacts | `src/infer.py`, reusable checkpoints and manifests |

Related from-scratch training examples: [sampleGPT](https://github.com/phtuananh-pro/sampleGPT), [sampleJokesGPT](https://github.com/phtuananh-pro/sampleJokesGPT).

## Licensing

Code: see [LICENSE](LICENSE). Wikidata facts: CC0. Wikipedia text and derivatives: CC BY-SA 4.0; see [article attribution and revisions](geography/knowledge/manifest.json). External model and humor sources retain their own licenses.

### Controlled post-DPO evaluation

```powershell
python -m src.eval_factual --device cuda --dpo checkpoints/03_dpo
python -m src.eval_dpo_probe --reference-checkpoint checkpoints/02_sft --dpo-checkpoint checkpoints/03_dpo --train-data data/dpo/train.jsonl --validation-data data/dpo/validation.jsonl
```

The first command repeats the same SFT validation questions across all four stages, exports DPO versus SFT metric deltas and human factual/humor review columns. Grade humor independently of truth; do not infer factual accuracy from lexical overlap. The second measures preference margins on held-out pairs. See [France DPO audit](geography/dataset/dpo/FR_audit.md). SFT holdout is not necessarily DPO holdout.
