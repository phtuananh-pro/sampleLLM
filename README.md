# sampleLLM — Funny Geography Chatbot

A companion implementation of [Frontier Models guide (FMg), Part V: LLMs in Reality](https://frontiermodels.guide/). The goal is to understand how a pretrained foundation model becomes a specialized assistant through successive training stages, using real code, datasets, training objectives and checkpoints that readers can inspect and reproduce on consumer hardware.

The concrete example is an English-language geography chatbot that answers factual questions about countries with contextually appropriate humor. Geography provides a well-defined knowledge domain; humor introduces a behavioral preference beyond factual accuracy. The chatbot is a teaching vehicle, not the main objective of the project.

## Relationship to FMg

While [sampleGPT](https://github.com/phtuananh-pro/sampleGPT) and [sampleJokesGPT](https://github.com/phtuananh-pro/sampleJokesGPT) illustrate training a small decoder-only Transformer from random initialization, sampleLLM starts from an existing Qwen3.5 Base model. It illustrates the practical lifecycle of adapting a foundation model to a specific domain and desired assistant behavior.

```text
Qwen3.5 Base    Pretrained foundation model (frozen)
      |
01_cpt          Continued pretraining: geography text
      |
02_sft          Supervised fine-tuning: questions and answers
      |
03_dpo          Direct preference optimization: preferred vs rejected answers
      |
                Inference
```

| FMg chapter | What this repository demonstrates |
|---|---|
| V.1 — The Real LLM Pipeline | Successive stages, distinct objectives and checkpoint lineage |
| V.2–V.4 — Data collection, cleaning and mixtures | Source provenance, curated corpora, training/validation splits and task-specific datasets |
| V.5 — Pretraining the Base Model in Practice | Continued pretraining (CPT): domain adaptation through causal next-token prediction, starting from existing weights |
| V.6 — Post-Training | SFT: learn assistant responses from demonstrations; DPO: optimize relative preferences against a frozen SFT reference |
| V.6 — Parameter-efficient fine-tuning | LoRA: learn low-rank parameter updates without retraining the entire backbone |
| V.7 — Evaluation | Inspect factual accuracy, humor, preference margins and natural response termination |
| V.8–V.9 — Inference and model artifacts | Generate with fixed learned weights; reuse cumulative adapters with a matching pretrained base |

The same frozen backbone is used across a training lineage; each stage changes the cumulative LoRA adapter, not the underlying pretrained weights. Readers can compare the behavior of the base, CPT, SFT and DPO checkpoints to understand what each objective contributes. CPT is not training a foundation model from scratch, and DPO is not a substitute for learning factual content or useful assistant behavior during earlier stages.

The project deliberately excludes RAG, external search, agent orchestration and serving at scale so that the effects of training can be studied directly. One country is sufficient to demonstrate the complete lifecycle; all 194 country datasets are available for optional larger experiments.

**Start here:** install, download the 2B base and try the included France checkpoint. Training is optional.

## 1. Installation

Clone the repository and run the commands from its root. Python 3.12 is recommended.

**Windows (PowerShell):**

```powershell
py -3.12 -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
```

**Linux (Bash):**

```bash
python3.12 -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
```

The commands above install CUDA-enabled PyTorch for NVIDIA GPUs. For a CPU-only installation (including macOS), use `requirements-cpu.txt` instead of `requirements.txt`. A compatible NVIDIA driver is required for CUDA.

Check GPU availability:

```bash
python -c "import torch; print('CUDA available:', torch.cuda.is_available())"
```

CPU inference uses FP32; CUDA uses BF16 when supported, otherwise FP16. GPU training is recommended. Clean CPU-only inference has not been independently verified.

## 2. Download pretrained model

Choose one official **Base** model (not the instruction-tuned variant):

| Model | Use |
|---|---|
| [Qwen3.5-2B-Base](https://huggingface.co/Qwen/Qwen3.5-2B-Base) | Default; required for the included France adapter. |
| [Qwen3.5-0.8B-Base](https://huggingface.co/Qwen/Qwen3.5-0.8B-Base) | Smaller alternative for new training experiments; not yet validated end to end in this project. |

```bash
# Default: 2B
python -m src.download_pretrained --model 2B

# Alternative: 0.8B (use a fresh checkpoint directory/lineage)
python -m src.download_pretrained --model 0.8B
```

Run **one** of these commands, not both in the same checkpoint directory. The downloader stores the model in `checkpoints/00_pretrained/` and pins the resolved upstream revision in its stage manifest. It reuses a matching download and refuses an incompatible existing checkpoint. Use `--revision` to specify a known upstream commit SHA.

If changing model size, move the existing `checkpoints/` directory outside the repository or use a separate clone before downloading and training again. Adapters from different base models or revisions must not be mixed.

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

Start with France (`FR`) instead of all countries. Its curated datasets are already committed. No Wikipedia download, external API or dataset generation is needed.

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
| [CPT](reports/train_cpt_2026-11-26_18-28-06_915252.md) | 39 / 4 packed sequences | 1 | 3m 18s | 5.61 GiB |
| [SFT](reports/train_sft_2026-11-26_19-12-46_685517.md) | 1,240 / 85 | 3 | 3h 28m 49s | 5.59 GiB |
| [DPO](reports/train_dpo_2026-11-27_14-34-19_144728.md) | 243 / 17 pairs | 1 | 18m 37s | 6.88 GiB |

These are individual measured runs, not a benchmark of the one-epoch command above. SFT selected epoch 1 by validation loss in the recorded three-epoch run. VRAM is the PyTorch allocator high-water mark, not total device usage. The 0.8B alternative has not been benchmarked here.

For 2B inference, plan for around 8 GiB VRAM or 16 GiB system RAM on CPU. These are estimates, not measured minima. The France DPO adapter weighs approximately 64 MiB (excluding the frozen base and tokenizer).

## 7. Train all countries (optional, expensive)

The frozen [world-v1 dataset](geography/dataset/world_v1/manifest.json) covers all 194 entries in the country index.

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

## 8. Evaluation and diagnostics (optional)

These commands are useful for studying training behavior, not required for ordinary inference.

<details>
<summary>Inspect model quality and compare stages</summary>

```bash
python scripts/validate_datasets.py all --countries FR
python -m src.eval_termination --checkpoint checkpoints/02_sft --validation-data data/sft/validation.jsonl --device cuda --max-new-tokens 128
python -m src.eval_factual --device cuda --dpo checkpoints/03_dpo
python -m src.eval_dpo_probe --reference-checkpoint checkpoints/02_sft --dpo-checkpoint checkpoints/03_dpo --train-data data/dpo/train.jsonl --validation-data data/dpo/validation.jsonl
python -m src.eval_geography --device cuda --max-prompts 10
```

Adjust the country scope to match prepared data. Factual and DPO evaluations require the corresponding trained stages. Assess factual accuracy, contextual humor, and natural termination separately; lexical overlap and preference margins do not establish truth. Held-out questions do not necessarily test unseen facts.

</details>

<details>
<summary>Debug token supervision or run a small integration test</summary>

```bash
python -m pytest -q
python -m src.debug_embeddings
python -m src.debug_sft --checkpoints checkpoints/00_pretrained checkpoints/01_cpt checkpoints/02_sft --device cuda --audit-trainer --trainer-checkpoint checkpoints/02_sft
```

For a small mechanical test, use the pipeline with `--profile test --countries FR --max-steps 3 --skip-compare` on a fresh lineage. Do not treat smoke checkpoints as trained chatbot quality.

The historical single-example memorization probe tests whether SFT can learn both answer content and natural termination; it is not evidence of generalization:

```bash
python -m src.train --stage sft --checkpoint checkpoints/01_cpt --output checkpoints/02_sft_probe --train-data data/sft/train.jsonl --validation-data data/sft/train.jsonl --max-train-examples 1 --max-eval-examples 1 --max-steps 100 --learning-rate 5e-5 --device cuda --batch-size 1 --gradient-accumulation-steps 1 --context-length 512 --log-steps 10
python -m src.eval_termination --checkpoint checkpoints/02_sft_probe --validation-data data/sft/train.jsonl --max-examples 1 --device cuda --max-new-tokens 128
```

Never use this probe as the parent of the final SFT model.

</details>

## 9. Why Qwen3.5 Base? The token termination problem

An earlier experiment with Qwen3-0.6B-Base exposed an important distinction: learning what to answer is not the same as learning when to stop.

- EOS (`<|endoftext|>`) marks the end of a text sequence. EOT (`<|im_end|>`) marks the end of a conversational turn. Training supervises the appropriate EOT token using the native chat template; inference recognizes both as stop tokens.
- With the original Qwen3-0.6B-Base frozen output head, 291 embedding/output rows were identical, including conversation-control tokens. Identical rows produce identical logits regardless of hidden state. Each token in that group had a theoretical probability ceiling of 1/291 (about 0.34%) under the full-vocabulary softmax.
- SFT learned ordinary answer content but struggled to emit the end-of-turn token. Increasing EOT loss weight and overfitting examples did not remove the structural constraint. A decoding length cap or repetition guard does not fix learned termination.
- Qwen3.5 Base model cards explicitly describe training conversation-control tokens to support LoRA with frozen embeddings. We switched to this family rather than altering the frozen output head.

This diagnosis concerns the tested Qwen3-0.6B checkpoint and frozen-embedding LoRA setup, not every Qwen3 model or every fine-tuning method. Selective embedding/output-head fine-tuning was not tested. Read the [full case study](docs/qwen3-base-case-study.md) for evidence and reproduction details.

## 10. Repository map and configuration

| Path | Purpose |
|---|---|
| `geography/` | Committed source snapshot, canonical datasets and audits |
| `scripts/` | Dataset preparation, validation and training pipeline |
| `src/` | Model loading, LoRA training, inference and evaluation |
| `trained_models/` | Distributed trained adapter checkpoints |
| `checkpoints/` | Local pretrained model and trained stages (Git-ignored) |
| `data/` | Generated trainer-facing datasets (Git-ignored) |
| `reports/` | Training and evaluation reports |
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

Source and dataset regeneration are maintainer tasks; see [geography_generation/README.md](geography_generation/README.md).

## Licensing

This is a multi-license repository:

| Component | License |
|---|---|
| Original source code and documentation | MIT — [LICENSE](LICENSE) |
| Qwen3.5 Base models and bundled tokenizer assets | Apache-2.0 (upstream) |
| Distributed France LoRA adapter | [Apache-2.0](trained_models/03_dpo_FR/LICENSE), to the extent of the project author's rights |
| Wikipedia text and copyrightable adaptations | CC BY-SA 4.0 |
| Wikidata structured data | CC0 |
| Imported humor source library | MIT as recorded by the source repositories |

See [THIRD_PARTY_LICENSES.md](THIRD_PARTY_LICENSES.md) for attribution, upstream terms and licensing limitations. The independently published FMg has its own license. No license grant here overrides third-party rights, including any applicable ShareAlike obligations.
