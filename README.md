# sampleLLM — Funny Geography Chatbot

A practical companion to [Frontier Models guide (FMg), Part V: LLMs in Reality](https://frontiermodels.guide/). The goal is to go through the main model-training stages of Part V: reuse a pretrained base model, then perform continued pretraining (CPT), supervised fine-tuning (SFT) and direct preference optimization (DPO).

We build a specialized English-language geography chatbot that gives factual answers about countries with relevant humor. Geography provides a concrete knowledge domain for CPT; question-answer demonstrations teach assistant behavior during SFT; DPO teaches preferences for factual and appropriately humorous answers.

This project focuses on training the model itself, not retrieval, tool calling, or agent orchestration. For those aspects of building an assistant, see the companion project [sampleFMgLLM](https://github.com/phtuananh-pro/sampleFMgLLM).

**Hardware:** an NVIDIA GPU with CUDA is strongly recommended for training, which can take much longer on a CPU-only PC. A CPU-only PC with sufficient RAM can run inference using the included France checkpoint without retraining.

## Relationship to FMg

While [sampleGPT](https://github.com/phtuananh-pro/sampleGPT) and [sampleJokesGPT](https://github.com/phtuananh-pro/sampleJokesGPT) illustrate training small Transformers from random initialization, sampleLLM starts with an existing pretrained foundation model.

```text
00_pretrained   Reuse Qwen3.5 Base
      |
01_cpt          Learn domain text (next-token prediction)
      |
02_sft          Learn question-answer behavior (supervised fine-tuning)
      |
03_dpo          Learn response preferences (direct preference optimization)
      |
                Inference
```

| FMg Part V | What this repository illustrates |
|---|---|
| V.1 — The LLM pipeline | Training stages, objectives and checkpoint lineage |
| V.2–V.4 — Training data | Wikipedia source collection, dataset preparation and validation |
| V.5 — Pretraining | Reuse existing pretrained weights, then adapt to geography through CPT |
| V.6 — Post-training | SFT on desired answers; DPO on chosen/rejected answers |
| V.6 — PEFT / LoRA | Update low-rank adapters while keeping the base weights frozen |
| V.7 — Evaluation | Compare factual responses, preferences and natural termination |
| V.8–V.9 — Inference and artifacts | Generate with fixed weights and reusable cumulative adapters |

Each stage produces a checkpoint that can be inspected independently with the matching frozen base. One country is sufficient to demonstrate the complete training lifecycle. All 194 countries are available for larger experiments.

## 1. Installation

Requires Python 3.11 or later and a compatible Python/PyTorch environment. Clone the repository and run the following from its root. On Linux/macOS, `python` must refer to your Python 3 installation.

```bash
python -m venv .venv
```

Activate the environment:

- PowerShell: ` .\.venv\Scripts\Activate.ps1`
- Bash: `source .venv/bin/activate`

Install dependencies:

```bash
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
```

For a CPU-only PC (including macOS), use `requirements-cpu.txt` instead of `requirements.txt`. CUDA requires a compatible NVIDIA driver.

Check GPU availability:

```bash
python -c "import torch; print('CUDA available:', torch.cuda.is_available())"
```

## 2. Download pretrained model

Download [Qwen3.5-2B-Base](https://huggingface.co/Qwen/Qwen3.5-2B-Base), the default pretrained model and the model required by the included France DPO adapter.

```bash
python -m src.download_pretrained
```

The downloader stores the model under `checkpoints/00_pretrained/` and records its exact upstream revision. The base is downloaded once and reused. Use `--revision` to pin a known upstream commit.

Other supported pretrained models can be selected for new training experiments (see `python -m src.download_pretrained --help`). They require their own CPT, SFT and DPO training before specialized chatbot inference. The shipped France adapter is not interchangeable with a different model. Use a fresh checkpoint directory or separate clone when changing models.

## 3. Inference — no training required

The repository includes a trained France DPO adapter in [trained_models/03_dpo_FR](trained_models/03_dpo_FR/). It was trained on Qwen3.5-2B-Base with the CPT → SFT → DPO pipeline.

Download the 2B base as shown above. The shipped adapter expects `../00_pretrained` relative to itself. Copy it beside the downloaded base once (this command works in PowerShell and Bash):

```bash
python -c "import shutil; shutil.copytree('trained_models/03_dpo_FR', 'checkpoints/03_dpo_FR')"
```

Start the chatbot:

```bash
python -m src.infer --checkpoint checkpoints/03_dpo_FR --system= --no-repeat-ngram-size 0
```

Or ask a single question:

```bash
python -m src.infer --checkpoint checkpoints/03_dpo_FR --system= --no-repeat-ngram-size 0 --prompt "What is the capital of France?"
```

Try these questions:

- Which countries border France?
- What was the French Revolution?
- Why is the Eiffel Tower famous?

The device is selected automatically. Add `--device cuda` or `--device cpu` to select explicitly. Interactive turns are independent by default. The speaker labels are colored; use `--no-color` to disable them.

Only the frozen base and this cumulative adapter are needed: no CPT/SFT checkpoints or training datasets. The original training base revision SHA is not included in the distributed adapter manifest. For exact reproduction, obtain that SHA from the original `00_pretrained/stage_manifest.json` and use `--revision` when downloading the 2B base; otherwise the download pins the current upstream revision, whose equivalence to the training revision is not established.

This is an educational model, not a reliable geography reference. The France pilot is usable but still makes factual and humor mistakes.

## 4. Train the full pipeline for one country (recommended)

Start with France (`FR`) instead of all countries. Its curated datasets are already committed; see [dataset structure](geography/dataset/README.md). No Wikipedia download, external API or dataset generation is needed.

### 4.1 Prepare data

```bash
python scripts/prepare_data.py --profile full --countries FR --seed 42
```

This prepares and validates the CPT, SFT, DPO and evaluation data under `data/`.

### 4.2 Train CPT, SFT and DPO

Run the complete three-stage pipeline:

```bash
python scripts/run_pipeline.py --model 2B --stages all --profile full --countries FR --device cuda --sft-epochs 1 --skip-compare
```

For a new 0.8B lineage, use `--model 0.8B` instead. The pipeline reuses the matching pretrained download and prepared data. One SFT epoch is a quick starting budget, not a guarantee of the same behavior as the released France adapter.

| Stage | What it learns | Output |
|---|---|---|
| CPT | Next-token prediction on geography text | `checkpoints/01_cpt` |
| SFT | Accurate, assistant-style responses with contextual humor | `checkpoints/02_sft` |
| DPO | Preference for better answers relative to frozen SFT | `checkpoints/03_dpo` |

### 4.3 Run inference on your trained model

```bash
python -m src.infer --checkpoint checkpoints/03_dpo --system= --no-repeat-ngram-size 0
```

To train another country, replace `FR` with its ISO code (for example `VN` or `US`) and start a fresh CPT/SFT/DPO lineage. Archive existing training checkpoints first; the pipeline refuses to overwrite them by default. The included France adapter under `trained_models/` remains unchanged.

## 5. Study each training stage separately

After preparing the dataset, train and inspect each stage before proceeding:

```bash
# CPT
python -m src.train --stage cpt --device cuda
python -m src.infer --checkpoint checkpoints/01_cpt --mode completion --prompt "France is a country in"

# SFT
python -m src.train --stage sft --device cuda --epochs 1
python -m src.infer --checkpoint checkpoints/02_sft --system= --no-repeat-ngram-size 0

# DPO
python -m src.train --stage dpo --device cuda --epochs 1
python -m src.infer --checkpoint checkpoints/03_dpo --system= --no-repeat-ngram-size 0
```

CPT starts from the pretrained base; SFT inherits the CPT adapter; DPO inherits SFT and scores preferences against a frozen SFT reference. Try similar prompts before and after each stage. Do not continue to DPO if SFT cannot answer questions or terminate reliably.

Use `--help` for individual scripts. The pipeline also accepts `--stages cpt`, `sft`, `dpo`, `cpt+sft` and `sft+dpo`. Downstream stages require the matching earlier checkpoints.

## 6. Training time and hardware

Measured France runs with Qwen3.5-2B-Base, RTX 3060 12 GB, BF16 LoRA rank 16, context 512, batch size 1 and gradient accumulation 8:

| Stage | Train / validation | Epochs | Elapsed | Peak reserved VRAM |
|---|---:|---:|---:|---:|
| CPT | 39 / 4 packed sequences | 1 | 3m 18s | 5.61 GiB |
| SFT | 1,240 / 85 | 3 | 3h 28m 49s | 5.59 GiB |
| DPO | 243 / 17 pairs | 1 | 18m 37s | 6.88 GiB |

These are individual measured runs, not a benchmark of the one-epoch command above. SFT selected epoch 1 by validation loss in the recorded three-epoch run. VRAM is the PyTorch allocator high-water mark, not total device usage. The 0.8B alternative has not been benchmarked here.

For 2B inference, plan for around 8 GiB VRAM or 16 GiB system RAM on CPU. These are estimates, not measured minima. The France DPO adapter weighs approximately 64 MiB (excluding the frozen base and tokenizer).

## 7. Train all countries (optional, expensive)

The committed [geography dataset](geography/dataset/README.md) covers all 194 entries in the country index.

| Stage | Train | Validation |
|---|---:|---:|
| CPT source passages (packed during training) | 21,682 | 2,369 |
| SFT | 24,926 | 2,018 |
| DPO | 17,220 | 1,363 |

There are also 1,209 evaluation prompts. Most non-France examples were generated deterministically from the committed sources; their quality and diversity are not equivalent to the curated France pilot. See [dataset documentation](geography/dataset/README.md).

**Full-world training has not been run and is not planned for this educational release because of its compute cost.** The procedure remains available for readers with sufficient hardware and time.

### Estimated time and cost

The following is a planning estimate for one epoch per stage with Qwen3.5-2B-Base on a single RTX 3060 12 GB, using the France measurements in Section 6 as a reference. The world corpus has not been trained.

| Stage | Extrapolation basis | Estimated time |
|---|---|---:|
| CPT | 24,051 source passages vs 183 for France (167 train + 16 validation); packed sequence counts are unknown | ~7 h |
| SFT | 26,944 train + validation records vs 1,325 for France; normalize the measured three-epoch run to one epoch | ~24 h |
| DPO | 18,583 train + validation pairs vs 260 for France | ~22 h |
| **Total** | **One epoch per stage** | **~53 h (2.2 days)** |

The estimate scales measured stage wall times by dataset size, not model FLOPs. CPT passage lengths, packing efficiency, SFT/DPO token lengths, validation overhead and hardware/software throughput may differ substantially. Allow **40–80 GPU-hours** as an illustrative planning range, not a measured confidence interval. Additional epochs, retries and full evaluation increase the budget.

| Execution scenario | Assumed rate | Estimated cost (40–80 h) |
|---|---|---:|
| Existing local PC | 250–350 W whole-system average, €0.25/kWh | €2.50–€7 electricity |
| Rented GPU at comparable effective throughput | $0.30–$0.80 per GPU-hour | $12–$64 compute |

These rates are illustrative assumptions, not measured power consumption or current cloud quotes. Cloud storage, taxes, setup time and data transfer are excluded. A different GPU requires a new throughput estimate; 0.8B may reduce compute but has not been benchmarked here. The principal cost of the local run is machine occupancy and iteration time, not electricity.

### Run the full-world pipeline

Start from a fresh lineage, keeping a matching downloaded base. Move existing `01_cpt`, `02_sft` and `03_dpo` checkpoints outside the training directory before launching.

```bash
python scripts/prepare_data.py --profile full --countries all --force
python scripts/run_pipeline.py --model 2B --stages all --profile full --countries all --device cuda --sft-epochs 1 --skip-compare
```

Use `--model 0.8B` with a fresh 0.8B lineage for a smaller experiment. Preparation validates the frozen data and tokenizer contract. The full pipeline retains stage validation; `--skip-compare` only disables the expensive final comparison.

## 8. Evaluation (optional)

After training, evaluate the model and compare the four checkpoints:

```bash
python -m src.eval_geography --device cuda --max-prompts 10
```

Check whether SFT responses end naturally:

```bash
python -m src.eval_termination --checkpoint checkpoints/02_sft --validation-data data/sft/validation.jsonl --device cuda --max-new-tokens 128
```

Evaluation reports are generated locally. Assess factual accuracy and humor separately; automatic scores alone do not establish either.

## 9. Why Qwen3.5 Base?

A chatbot must learn both what to answer and when to stop. Some base models, including the Qwen3-0.6B-Base checkpoint tested here, have identical output embeddings for multiple conversation-control tokens. With the output head frozen during LoRA, the model cannot learn to reliably distinguish those tokens, even when the correct end-of-turn token is included in SFT.

Qwen3.5 Base provides pretrained conversation-control tokens better suited to this adaptation method. This is why the project uses Qwen3.5 rather than Qwen3. The native chat template teaches the assistant end-of-turn token during SFT, and inference stops when the appropriate termination token is generated.

## 10. Repository map and configuration

| Path | Purpose |
|---|---|
| `geography/` | Committed source snapshot, canonical datasets and audits |
| `scripts/` | Dataset preparation, validation and training pipeline |
| `src/` | Model loading, LoRA training, inference and evaluation |
| `trained_models/` | Distributed trained adapter checkpoints |
| `checkpoints/` | Local pretrained model and trained stages (Git-ignored) |
| `data/` | Generated trainer-facing datasets (Git-ignored) |
| `reports/` | Locally generated training and evaluation reports (Git-ignored) |
| `tests/` | Automated tests |

Common training options:

| Option | Purpose / default |
|---|---|
| `--epochs` | Number of training passes |
| `--learning-rate` | CPT 1e-4; SFT 5e-5; DPO 5e-6 |
| `--context-length` | Training sequence length (512) |
| `--batch-size` / `--gradient-accumulation-steps` | Microbatch size (1) / accumulation (8) |
| `--lora-rank` / `--lora-alpha` | CPT adapter dimensions (16 / 32); SFT and DPO inherit the layout |
| `--beta` | DPO preference strength (0.1) |

Pipeline-specific options include `--sft-epochs`, `--sft-epoch-checkpoints` and `--overwrite-checkpoints`. The last option archives and replaces selected outputs; use it only intentionally. Individual stages support `--overwrite-checkpoint` (singular).

The source knowledge and training datasets are already committed. See [Dataset structure](geography/dataset/README.md).

## Licensing

This is a multi-license repository:

| Component | License |
|---|---|
| Original source code and documentation | MIT — [LICENSE](LICENSE) |
| Qwen3.5 Base models and bundled tokenizer assets | Apache-2.0 (upstream) |
| Distributed France LoRA adapter | [Apache-2.0](trained_models/03_dpo_FR/LICENSE), to the extent of the project author's rights |
| Wikipedia text and copyrightable adaptations | CC BY-SA 4.0 |
| Wikidata structured data | CC0 |

See [THIRD_PARTY_LICENSES.md](THIRD_PARTY_LICENSES.md) for attribution, upstream terms and licensing limitations. The independently published FMg has its own license. No license grant here overrides third-party rights, including any applicable ShareAlike obligations.
