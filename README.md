## Curated three-country pilot (v2)

The full profile uses only France, Vietnam and the USA from committed
`geography/dataset/` JSONL files. It preserves their fixed splits and never
regenerates generic questions from Wikipedia. The test profile is a tiny
subset for smoke tests, not a quality benchmark.

```powershell
python scripts/prepare_data.py --profile full
python scripts/run_pipeline.py --stages all --profile full --device auto
```

The pipeline prepares data automatically. For a short execution check use
`python scripts/run_pipeline.py --stages all --profile test --max-steps 3 --skip-compare`.
Use `--overwrite-checkpoints` only when intentionally replacing existing checkpoints.

Full profile: CPT 446 train / 43 validation; SFT and DPO each 730 train /
51 validation; 48 evaluation prompts. Every country has at least 30 training
pairs per substantive H2 in SFT and DPO. Source-anchor checks are not independent
human factual or humor review. Evaluation questions are held out, but facts may
overlap training. Other countries remain archived in the raw directory and are
not consumed by this profile.

# sampleLLM — Funny Geography Chatbot

A practical, small-scale illustration of **[Frontier Models Guide (FMg), Part V: LLMs in Reality](https://frontiermodels.guide/)**, using a **pretrained foundation model** instead of repeating the from-scratch pretraining already illustrated by `sampleGPT` and `sampleJokesGPT`.

**Goal:** compare four independently loadable model states, keeping all geography knowledge *inside the weights* at inference. No retrieval, RAG, web queries or agent runtime.

```text
COMMITTED INPUT                          MODEL LIFECYCLE
geography/source/   (Wikidata CC0)       00_pretrained  Qwen3-0.6B-Base
geography/knowledge/ (Wikipedia CC BY-SA)       |
         |                                      v
         +-> deterministic datasets   01_cpt   continued pretraining (LoRA)
                      |                         |
                      +---- grounded Q&A ------> 02_sft   supervised fine-tuning
                      |                         |
                      +---- ranked responses -> 03_dpo   preference optimization
                                                |
                                           direct inference
```

`00_pretrained` contains the downloaded immutable upstream model and its tokenizer. `01_cpt`, `02_sft`, and `03_dpo` are **cumulative LoRA adapters**, not three copies of the full 0.6B backbone.

## 1. Install

Python 3.12 is recommended. Use a dedicated virtual environment, with NVIDIA CUDA support for GPU training (tested target: **RTX 3060 12 GB**, but VRAM fit still requires a local pilot).

Windows PowerShell, from the repository root:

```powershell
py -3.12 -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
python -c "import torch,peft,trl; print('CUDA:',torch.cuda.is_available()); print('GPU:',torch.cuda.get_device_name(0) if torch.cuda.is_available() else 'CPU only')"
```

On Linux, activate with `source .venv/bin/activate` instead. The repo pins Transformers/TRL/Torch versions in `requirements.txt`; use a compatible CUDA wheel for your OS/driver. Initial installation needs internet.

## 2. Prepare datasets

**All 194 country articles are already committed to Git.** Do not run Wikipedia/Wikidata download scripts. One local command creates four stage datasets:

```powershell
python scripts/prepare_data.py --profile test
python scripts/validate_datasets.py all
```

For the full source corpus:

```powershell
python scripts/prepare_data.py --profile full
```

The process checks the article revisions and SHA-256 hashes, then produces:

| Folder (Git-ignored) | Use |
|---|---|
| `data/cpt/train.txt`, `validation.txt` | Wikipedia paragraphs for next-token continued pretraining |
| `data/sft/train.jsonl`, `validation.jsonl` | Geography questions + correct answers |
| `data/dpo/train.jsonl`, `validation.jsonl` | Accurate playful vs accurate plain response pairs |
| `data/eval/geography_eval.jsonl` | Differently worded held-out evaluation prompts |

Each stage has a source-fingerprint manifest. `test` uses fewer article paragraphs for a mechanics check; `full` uses the complete cleaned text. **No FineWeb-Edu download, new tokenizer training, or artificial Wikipedia repetition is required.**

The SFT/DPO examples are deliberately educational rather than production-grade: chiefly capitals, continents and short Wikipedia excerpts; DPO uses simple deterministic humor variants. Article coverage is much broader than the Q&A coverage. Eval phrasing is held out, but underlying country facts overlap with training.

**Humor dataset development:** A separate, committed [humor source library](geography/dataset/dpo/humor/README.md) now contains 1,440 English jokes and topic labels imported from sampleJokesGPT. These are **style references, not DPO preference pairs**, and are not silently mixed into current training. Improving geography-grounded witty replies requires curated `chosen/rejected` preferences and verification of factual claims. Candidate additional humor datasets and their licensing are recorded in that source README.

## 3. Training

First download the upstream **Base, not Instruct** model once:

```powershell
python -m src.download_pretrained
```

This pins the resolved Hugging Face revision of [Qwen3-0.6B-Base](https://huggingface.co/Qwen/Qwen3-0.6B-Base) under `checkpoints/00_pretrained/`, with a provenance manifest. Model weights are Git-ignored.

### Recommended RTX 3060 pilot

Run **a few CPT optimizer steps** before launching a whole pipeline. The separate output name preserves the real lineage paths:

```powershell
python -m src.train --stage cpt --output checkpoints/01_cpt_pilot --max-steps 3 --context-length 512 --batch-size 1 --gradient-accumulation-steps 8 --device cuda --log-steps 1 --disable-tqdm
```

For full stage execution, start with no `checkpoints/01_cpt`, `02_sft`, or `03_dpo` directories:

```powershell
python scripts/run_pipeline.py --stages all --profile full --device cuda
```

The pipeline prepares the datasets, downloads/reuses the pinned source model, trains CPT → SFT → DPO, compares checkpoints and records a report in `reports/`. Existing trained checkpoint directories are **never silently overwritten**.

### Rerun one stage and replace an existing checkpoint

For example, **rerun DPO using your existing CPT and SFT checkpoints** (CPT and SFT are not retrained):

```powershell
python scripts/run_pipeline.py --stages dpo --profile full --device cuda --overwrite-checkpoints
```

Or replace a single training output directly:

```powershell
python -m src.train --stage dpo --device cuda --overwrite-checkpoint
```

Without the overwrite flag, a checkpoint collision fails **before the pipeline begins training**. With the flag, only stages selected by `--stages` may be replaced. The old checkpoint remains intact until the new adapter/tokenizer/manifest is saved and validated in `checkpoints/.pending-03_dpo`; then it is moved to `03_dpo.backup-YYYYMMDD_HHMMSS` before the new checkpoint is published. Backups are not deleted automatically.

**Do not use `--stages all --overwrite-checkpoints` to rerun only DPO**: it explicitly retrains and replaces **CPT and SFT as well**, potentially spending hours unnecessarily. If a previous run crashed and left `checkpoints/.trainer-03_dpo` or `checkpoints/.pending-03_dpo`, inspect those unfinished directories first; overwrite does not silently remove them.

Individual stages can also be run after the previous checkpoint exists:

```powershell
python -m src.train --stage cpt --device cuda
python -m src.train --stage sft --device cuda
python -m src.train --stage dpo --device cuda
```

**Default memory-first settings:** batch size 1, gradient accumulation 8, sequence cap 512 tokens, LoRA rank 16, no 4-bit quantization. BF16 is used if supported by the GPU, otherwise FP16. Actual VRAM usage depends on software versions and batch lengths. If a pilot exceeds 12 GB, reduce `--context-length` (for example 256) before changing anything else.

Each stage prints local timestamps, **optimizer step / total steps**, loss, learning rate, elapsed time, approximate ETA, checkpoint architecture, trainable parameter count, and total elapsed duration. `stage_manifest.json` records checkpoint ancestry, tokenizer identity, training arguments, data fingerprint, steps and measured losses.

After every successful CPT, SFT or DPO training invocation (including direct `python -m src.train`), the same detailed Markdown report is printed to the console and saved as `reports/train_<stage>_<YYYY-MM-DD_HH-MM-SS_microseconds>.md`. It includes initial/final validation loss, mean training loss, stage and Trainer durations, dataset paths and hashes, effective/requested arguments, hardware/model parameters, available token/preference metrics and per-epoch validation. CUDA reports show measured PyTorch peak allocated and reserved VRAM per visible GPU, in MiB and relative to device capacity. They exclude memory used outside the PyTorch allocator or by other processes; CPU runs report not applicable. The pipeline keeps its separate aggregate report and links each stage report.

### Assistant answer termination (Qwen3)

Qwen3 chat templates end assistant turns with the pretrained special token `<|im_end|>`. SFT examples supervise this token as part of the assistant completion; inference passes it as a generation stop token. The tokenizer vocabulary and pretrained token IDs are unchanged. Training now checks that every SFT row keeps `<|im_end|>` inside its supervised span and within the context limit, because TRL truncates overlong sequences from the right. This check runs for direct SFT training as well as prepared datasets.

Evaluate an existing Run 4 checkpoint without updating weights:

```powershell
python -m src.eval_termination --checkpoint checkpoints/02_sft --validation-data data/sft/validation.jsonl --device cuda --max-new-tokens 128
```

The timestamped report in `reports/` measures assistant-span `<|im_end|>` labels, teacher-forced probability/top-1 at the actual assistant end token, and free-generation stop behavior on the held-out validation split. It separates missing, masked and truncated targets and includes reference/generated text. Length and exact-prefix flags are review aids only; they do not judge semantic correctness. Termination measurements alone do not establish factual correctness.

### Optional termination-weighted SFT

`--termination-loss-weight` defaults to `1.0`, which selects TRL's original `SFTTrainer` and loss path. Values above `1.0` select the optional weighted trainer with normalized weighted cross-entropy: the denominator is the sum of supervised target weights across the full gradient-accumulation window. Only supervised assistant `<|im_end|>` targets receive the configured weight; prompt and padding labels remain masked, and other completion targets retain weight 1. CPT and DPO do not use this option. It is an experiment setting, not a prescribed value.

An SFT checkpoint can explicitly continue into another SFT run with `--continue-sft`. This loads its existing cumulative LoRA weights and writes a separate checkpoint. It starts a fresh optimizer and scheduler; it does not resume their internal state. The manifest records the parent checkpoint and continuation semantics.

Example Run 5 continuation from Run 4 (not executed as part of this change):

```powershell
python -m src.train --stage sft --continue-sft --checkpoint checkpoints/02_sft --output checkpoints/02_sft_run5_term10 --termination-loss-weight 10 --learning-rate 1e-5 --epochs 1 --device cuda --context-length 512 --batch-size 1 --gradient-accumulation-steps 8
python -m src.eval_termination --checkpoint checkpoints/02_sft_run5_term10 --validation-data data/sft/validation.jsonl --device cuda --max-new-tokens 128
```

Compare checkpoints by running the same validation dataset, device, token limit, and decoding settings for each:

```powershell
python -m src.eval_termination --checkpoint checkpoints/02_sft --validation-data data/sft/validation.jsonl --device cuda --max-new-tokens 128
python -m src.eval_termination --checkpoint checkpoints/02_sft_run5_term10 --validation-data data/sft/validation.jsonl --device cuda --max-new-tokens 128
```

Review the reports side by side, including failed generations. A higher termination rate can coexist with worse answers, so also inspect text and run the separate geography evaluation for factual checks.

## 4. Inference and comparison

Run each **fixed-weight** checkpoint independently (GPU or CPU):

```powershell
python -m src.infer --checkpoint checkpoints/00_pretrained --mode completion --prompt "France is a country"
python -m src.infer --checkpoint checkpoints/01_cpt --mode completion --prompt "France is a country"
python -m src.infer --checkpoint checkpoints/02_sft --prompt "What is the capital of France?"
python -m src.infer --checkpoint checkpoints/03_dpo --prompt "What is the capital of France?"
```

Omit `--prompt` to use the interactive terminal chatbot. In automatic mode, the pretrained/CPT states perform **text completion**, and SFT/DPO perform **chat** via the **original Qwen tokenizer's chat template**.

```powershell
python -m src.compare_stages --max-prompts 10 --device cuda
```

This prints the same evaluation questions across all four checkpoints, with simple factual diagnostics; humor and factual reliability still require independent review. A small trained model can hallucinate even well-known facts.

## 5. What this teaches from FMg Part V

This repository operationalizes the **model-state/checkpoint lifecycle**, not the whole production runtime described in Part V. Read [FMg](https://frontiermodels.guide/) → **Part V: LLMs in Reality**, especially:

| FMg chapter / concept | Code / experiment |
|---|---|
| **V.2–V.4 — data collection, cleaning and mixture** | Reviewed country index, frozen Wikipedia revisions, deterministic examples, data/provenance manifests |
| **V.5 §16 — continued pretraining** | `01_cpt`: next-token optimization on geography text; measures whether domain adaptation helps |
| **V.6 — post-training (SFT)** | `02_sft`: completion-only supervised loss to teach answers, not just continuations |
| **V.6 §9 — Direct Preference Optimization** | `03_dpo`: increase the chosen/rejected preference margin relative to a frozen SFT reference |
| **V.6 §18 — LoRA / parameter-efficient adaptation** | Frozen Qwen backbone plus trainable low-rank matrices, `W' = W + AB` |
| **V.7 — evaluation** | Held-out prompts, factual regression checks, before/after checkpoint comparison |
| **V.8–V.9 — inference and model artifacts** | Fixed checkpoint weights; reusable adapter files and traceable tokenizer/model lineage |

**CPT** modifies a pretrained language-model distribution using domain text; it may improve geographic continuation but can also cause forgetting. **SFT** changes the response policy through explicit examples. **DPO** changes relative answer preference, not the underlying facts. **LoRA** keeps the large weight matrix frozen and trains small added low-rank updates, reducing GPU memory use. In DPO, two named adapters on one backbone make the frozen **SFT reference** visible without loading a second full Qwen backbone.

**Critical experiments:** Compare CPT against the original Base and DPO against SFT on the *same* prompts. A lower training loss alone is not evidence of better factuality, humor, or generalization. Training changes weights; inference and any external application runtime do not.

Related examples: [sampleGPT](https://github.com/phtuananh-pro/sampleGPT) and [sampleJokesGPT](https://github.com/phtuananh-pro/sampleJokesGPT) illustrate Part IV-scale training from scratch. `sampleFMgLLM` separately addresses retrieval and application runtime, which are intentionally absent here.

## 6. Script arguments — quick reference

| Script | Key arguments |
|---|---|
| `scripts/prepare_data.py` | `--profile test\|full` (default full); `--seed 42`; `--force` regenerates derived local files |
| `python -m src.download_pretrained` | `--revision main\|<sha>`; `--output checkpoints/00_pretrained` |
| `python -m src.train` | **Required** `--stage cpt\|sft\|dpo`; optional `--checkpoint`, `--output`, `--train-data`, `--validation-data`; SFT: `--continue-sft`, `--termination-loss-weight 1.0` |
| `src.train` optimization | `--epochs 1`; `--max-steps -1` (epochs), `--learning-rate`, `--weight-decay 0.01`; `--seed 42` |
| `src.train` memory | `--device auto\|cuda\|cpu`; `--context-length 512`; `--batch-size 1`; `--eval-batch-size 1`; `--gradient-accumulation-steps 8` |
| `src.train` LoRA/DPO | CPT: `--lora-rank 16`, `--lora-alpha 32`, `--lora-dropout 0.05`; DPO: `--beta 0.1`. SFT/DPO inherit the CPT adapter layout |
| `src.train` logging/overwrite | `--log-steps 25`, `--disable-tqdm`, `--max-train-examples`, `--max-eval-examples`, `--overwrite-checkpoint` (opt-in safe replacement) |
| `scripts/run_pipeline.py` | `--stages all\|cpt\|cpt+sft\|sft\|sft+dpo\|dpo`; `--profile test\|full`; `--device`; `--max-steps`; `--context-length`; `--force-data`; `--skip-compare`; `--overwrite-checkpoints` |
| `python -m src.infer` | `--checkpoint`; `--mode auto\|completion\|chat`; `--prompt`; `--system`; `--max-new-tokens 100`; `--temperature 0`; `--device`; `--show-context-text` |
| `python -m src.eval_termination` | `--checkpoint`; `--validation-data`; `--device`; `--max-new-tokens 128`; optional `--max-examples`, `--output` |
| `python -m src.compare_stages` | `--pretrained`, `--cpt`, `--sft`, `--assistant`; `--eval-data`; `--max-prompts`; `--max-new-tokens 100`; `--device` |

Use `--help` on any script for the authoritative parser defaults.

## Licensing

Program code: [Apache-2.0](LICENSE). Structured geography facts: Wikidata **CC0**. Frozen/adapted Wikipedia articles and derivatives: **CC BY-SA 4.0**, with per-article attribution and source revisions in [geography/knowledge/manifest.json](geography/knowledge/manifest.json). Upstream Qwen model and external datasets retain their respective licenses. Do not relabel Wikipedia content as Apache-2.0.

## Full pilot evaluation (no retraining)

After training, run:

```powershell
python -m src.eval_geography --device cuda
```

Evaluates all 48 held-out questions and 51 SFT validation prompts across pretrained, CPT, SFT and DPO checkpoints; scores all 51 DPO validation preferences against SFT. Reports aggregate and per-country lexical metrics, preference margins, individual generations and inference statistics in `reports/geography_eval/report.json`. The full pipeline invokes this evaluator automatically unless `--skip-compare` is used. Use a distinct `--output` directory to preserve previous reports.

Lexical overlap is not factual accuracy. Review `human_review.csv` against evidence: factual accuracy 0=wrong, 1=partial, 2=correct; humor 0=absent/inappropriate, 1=mild, 2=contextual and effective; relevance 0=off-topic, 1=partial, 2=direct. Blank scores mean unreviewed, not zero. No external judge or API is used. The old prototype probe remains available for its original diagnostic purpose.

### France factual SFT experiment

France SFT v3 contains 1,240 training and 85 validation examples. It uses factual, concise completions, human-readable question variants and fact-group holdout, not humor. The previous France CPT, DPO and 16 held-out prompts are unchanged. DPO is intentionally skipped for this experiment. Reuse the existing France-only CPT checkpoint:

```powershell
python scripts/run_pipeline.py --profile full --countries FR --stages sft --device cuda --sft-epochs 10 --sft-learning-rate 5e-5 --sft-epoch-checkpoints --skip-compare --overwrite-checkpoints
```

The pipeline rebuilds derived datasets, validates them, evaluates and saves SFT at each epoch, retains the raw Trainer snapshots in a unique `.trainer-02_sft-epochs-*` workspace, and publishes the best validation-loss adapter to `checkpoints/02_sft` with a stage manifest. The archived previous SFT remains available. Raw epoch snapshots are Trainer artifacts, not standalone sampleLLM inference checkpoints. The old DPO checkpoint belongs to the previous SFT experiment and must not be treated as a descendant of the new SFT weights. Inference matching the training prompt format, without decoding guards:

```powershell
python -m src.infer --checkpoint checkpoints/02_sft --device cuda --system= --no-repeat-ngram-size 0
```

Evaluate factual accuracy and actual stop-token generation before any new DPO run. Ten epochs is a maximum experimental budget, not an assertion that it will generalize or reach loss 0.6.


### Read-only SFT debugging (before further training)

```powershell
python -m src.debug_sft --device cuda --audit-trainer
```

Uses the first local SFT training example by default (`--example-index` is zero-based). Compares identical semantic inputs across the available Qwen checkpoints in plain-text, native chat, prefilled non-thinking chat, and teacher-forced answer-prefix modes. Records exact token IDs, teacher-forced probabilities/ranks/top competitors, embedding norms for observed tokens, and whether input/output weights are tied. `--audit-trainer` additionally inspects an actual single-example weighted SFTTrainer dataloader batch, comparing its labels and IDs against reconstructed labels. No optimizer steps are taken; no weights or dataset files are changed. The timestamped JSON report records the input dataset SHA-256. Use `--checkpoints` to select a subset, `--max-new-tokens` to limit runtime, or `--device cpu` for a precision/device control. Single-token decoding can contain replacement characters even when full-sequence decoding is valid. These are diagnostics, not a quality benchmark.
