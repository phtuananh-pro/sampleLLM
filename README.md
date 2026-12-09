# sampleLLM - Funny Geography Chatbot

**[Try FunnyGeography on Hugging Face](https://huggingface.co/spaces/phtuananh-pro/FunnyGeography)** — no local installation or training required. Ask in English: *What is the capital of Vietnam?* or *Which countries border France?* This is an educational model; answers may be inaccurate.

A practical companion to [Frontier Models guide (FMg), Part V: LLMs in Reality](https://frontiermodels.guide/en/part_V_intro). The goal is to go through the main model-training stages of Part V: reuse a pretrained base model, then perform continued pretraining (CPT), supervised fine-tuning (SFT) and direct preference optimization (DPO).

We build a specialized English-language geography chatbot that gives factual answers about countries with relevant humor. Geography provides a concrete knowledge domain for CPT; question-answer demonstrations teach assistant behavior during SFT; DPO teaches preferences for factual and appropriately humorous answers.

This project focuses on training the model itself, not retrieval, tool calling, or agent orchestration. For those aspects of building an assistant, see the companion project [sampleFMgLLM](https://github.com/phtuananh-pro/sampleFMgLLM).

**Hardware:** an NVIDIA GPU with CUDA is strongly recommended for training, which can take much longer on a CPU-only PC. A CPU-only PC with sufficient RAM can run inference using the distributed SFT or DPO checkpoint without retraining.

## Deployment

The [FunnyGeography Space](https://huggingface.co/spaces/phtuananh-pro/FunnyGeography) serves the released all-country DPO checkpoint using Gradio and Hugging Face ZeroGPU. It is an example of deploying a trained LLM, not just training one.

| Component | Role |
|---|---|
| This GitHub repository | Source of truth for training, inference, datasets and deployment code |
| [Qwen3.5-2B-Base](https://huggingface.co/Qwen/Qwen3.5-2B-Base) | Frozen base weights downloaded from an immutable Hub revision |
| Hugging Face model repository | Cumulative DPO LoRA adapter, original tokenizer, chat template, provenance and release checksums |
| [FunnyGeography Space](https://huggingface.co/spaces/phtuananh-pro/FunnyGeography) | Gradio application, runtime dependencies and inference code |
| ZeroGPU | Shared GPU allocated on demand for the generation function |

```text
sampleLLM (GitHub)
    |-- package verified DPO adapter --> Hub model repository
    |-- publish serving code ---------> FunnyGeography Space
                                           |-- load pinned Qwen base
                                           |-- verify and load DPO adapter + tokenizer
                                           |-- generate answers on ZeroGPU
```

The publication script uploads the adapter separately from the Space source, pins the model-repository commit and release receipt hash, and configures the Space. Hugging Face builds the application using its README metadata and requirements.txt. At startup, the runtime verifies the assets, loads the BF16 base and attaches the cumulative LoRA adapter using PEFT. Adapter weights are initially read on CPU for ZeroGPU compatibility. The GPU-decorated request handler performs inference when compute is allocated.

No earlier training checkpoints, training datasets, merged model, quantization or RAG are required for deployment. Questions are independent, with the original chat template and decoding settings. A public model repository can be downloaded without a runtime token; private repositories require scoped read credentials. The intended release makes both the model and Space public, with the licenses and attribution described below.

For local Gradio, packaging, initial deployment, public release and code-only updates, see [deployment/README.md](deployment/README.md).

## Repository map and configuration

| Path | Purpose |
|---|---|
| `geography/` | Committed source snapshot, canonical datasets and audits |
| `scripts/` | Dataset preparation, validation and training pipeline |
| `src/` | Model loading, LoRA training, inference and evaluation |
| `trained_models/` | Distributed all-country SFT and DPO adapter checkpoints |
| `checkpoints/` | Local pretrained model and trained stages (Git-ignored) |
| `data/` | Generated trainer-facing datasets (Git-ignored) |
| `reports/` | Locally generated training and evaluation reports (Git-ignored) |
| `tests/` | Automated tests |
| `deployment/` | Gradio / ZeroGPU deployment, documentation and tests |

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
| V.1 - The LLM pipeline | Training stages, objectives and checkpoint lineage |
| V.2–V.4 - Training data | Wikipedia source collection, dataset preparation and validation |
| V.5 - Pretraining | Reuse existing pretrained weights, then adapt to geography through CPT |
| V.6 - Post-training | SFT on desired answers; DPO on chosen/rejected answers |
| V.6 - PEFT / LoRA | Update low-rank adapters while keeping the base weights frozen |
| V.7 - Evaluation | Compare factual responses, preferences and natural termination |
| V.8–V.9 - Inference and artifacts | Generate with fixed weights and reusable cumulative adapters |

Each stage produces a checkpoint that can be inspected independently with the matching frozen base. One country is sufficient to demonstrate the complete training lifecycle. All 194 countries are available for larger experiments.

## 1. Installation

Requires Python 3.11 or later and a compatible Python/PyTorch environment. Clone the repository and run the following from its root. 

```bash
python -m venv .venv

- PowerShell: 
.\.venv\Scripts\Activate.ps1
- Bash: 
source .venv/bin/activate

python -m pip install -r requirements.txt
```

For a CPU-only PC (including macOS), use `requirements-cpu.txt` instead of `requirements.txt`. CUDA requires a compatible NVIDIA driver.

Check GPU availability:

```bash
python -c "import torch; print('CUDA available:', torch.cuda.is_available())"
```

## 2. Download pretrained model

Download [Qwen3.5-2B-Base](https://huggingface.co/Qwen/Qwen3.5-2B-Base), the default pretrained model and the model required by the distributed all-country SFT and DPO adapters.

```bash
python -m src.download_pretrained
```

The downloader stores the model under `checkpoints/00_pretrained/` and records its exact upstream revision. The base is downloaded once and reused. Use `--revision` to pin a known upstream commit.

Other supported pretrained models can be selected for new training experiments (see `python -m src.download_pretrained --help`). They require their own CPT, SFT and DPO training before specialized chatbot inference. The distributed adapters are not interchangeable with a different model. Use a fresh checkpoint directory or separate clone when changing models.

## 3. Inference - no training required

The released checkpoints are cumulative LoRA adapters trained on all 194 entries in the country index using Qwen3.5-2B-Base. They are stored under `trained_models/`.

### 3.1 Released checkpoints

| Checkpoint | Training lineage | Saved adapter weights |
|---|---|---:|
| [SFT](trained_models/02_sft/) | Pretrained → CPT → SFT | 64.21 MiB |
| [DPO](trained_models/03_dpo/) | Pretrained → CPT → SFT → DPO | 64.21 MiB |

Both use the same frozen Qwen3.5-2B-Base backbone and native tokenizer. Each has 16,819,200 learned LoRA parameters (approximately 0.89% of the SFT runtime parameter count), rank 16, alpha 32, dropout 0.05, BF16 training and a training context of 512 tokens. The 64.21 MiB size is for the adapter weights alone, excluding tokenizer and manifest files. The DPO reference is frozen during training and is not part of the exported policy adapter.

The all-country pipeline completed on a mid-range NVIDIA GPU with 12 GB of VRAM, with one epoch per stage.

| Metric | CPT | SFT | DPO |
|---|---:|---:|---:|
| Training examples | 5,585 packed sequences | 24,926 | 17,220 pairs |
| Validation examples | 604 packed sequences | 2,018 | 1,363 pairs |
| Optimizer steps | 699 | 3,116 | 2,153 |
| Initial validation loss | 2.35824 | 1.70872 | 0.693147 |
| Final validation loss | 2.14352 | 0.731915 | 0.032023 |
| Validation loss reduction | 9.10% | 57.17% | 95.38% |

SFT validation token accuracy increased from 68.17% to 81.95%. DPO achieved 98.68% reference-adjusted validation preference accuracy. These losses and accuracies measure different training objectives, not factual correctness. The final independent checkpoint comparison was skipped during the recorded run.

Use SFT to inspect supervised assistant behavior and DPO to inspect the effect of preference optimization. The model tends to produce short factual answers with a humorous ending, reflecting its training data. It may confuse facts, hallucinate or fail to provide detailed explanations. It is an educational model, not a reliable geography reference.

### 3.2 Run the released checkpoints

Download the matching 2B base as shown in Section 2. For exact reproduction, use the revision recorded in the original training run's `checkpoints/00_pretrained/stage_manifest.json`. A prior run log for this training setup recorded revision `b1485b2fa6dfa1287294f269f5fb618e03d52d7c`; verify it against the original base manifest before treating it as the final release's pinned revision.

Each adapter expects the base at `../00_pretrained` relative to itself. Copy the released adapters beside the downloaded base once (PowerShell or Bash, with unused destination names):

```bash
python -c "import shutil; shutil.copytree('trained_models/02_sft', 'checkpoints/02_sft_world'); shutil.copytree('trained_models/03_dpo', 'checkpoints/03_dpo_world')"
```

Start the DPO chatbot:

```bash
python -m src.infer --checkpoint checkpoints/03_dpo_world --system= --no-repeat-ngram-size 0
```

Or run the SFT checkpoint for comparison:

```bash
python -m src.infer --checkpoint checkpoints/02_sft_world --system= --no-repeat-ngram-size 0
```

Ask a single question:

```bash
python -m src.infer --checkpoint checkpoints/03_dpo_world --system= --no-repeat-ngram-size 0 --prompt "What is the capital of Vietnam?"
```

Try questions about different countries, such as:

- Which countries border France?
- What is the capital of Vietnam?
- Where is Brazil located?

The device is selected automatically. Add `--device cuda` or `--device cpu` to select explicitly. Interactive turns are independent by default. Use `--no-color` to disable colored speaker labels.

Inference needs only the matching frozen base and the selected cumulative adapter, not its earlier checkpoints or any training datasets. The `_world` suffix in the local copy names keeps released models separate from new training outputs.

## 4. Train the full pipeline for one country (recommended)

Choose any valid two-letter ISO country code from the committed country index. The commands below use Vietnam (`VN`) as an example; replace it consistently with any other supported code (for example `FR`, `US` or `JP`). The source and curated datasets are already committed; see [dataset structure](geography/dataset/README.md). No external API, Wikipedia download or new example generation is required.

### 4.1 Prepare data

```bash
python scripts/prepare_data.py --profile full --countries VN --seed 42
```

This prepares and validates the CPT, SFT, DPO and evaluation data under `data/`.

### 4.2 Train CPT, SFT and DPO

Run the complete three-stage pipeline:

```bash
python scripts/run_pipeline.py --model 2B --stages all --profile full --countries VN --device cuda --sft-epochs 1 --skip-compare
```

For a new 0.8B lineage, use `--model 0.8B` instead. The pipeline reuses the matching pretrained download and prepared data. One SFT epoch is a quick starting budget. Results depend on the selected country's dataset and may differ from the released all-country adapters.

| Stage | What it learns | Output |
|---|---|---|
| CPT | Next-token prediction on geography text | `checkpoints/01_cpt` |
| SFT | Accurate, assistant-style responses with contextual humor | `checkpoints/02_sft` |
| DPO | Preference for better answers relative to frozen SFT | `checkpoints/03_dpo` |

### 4.3 Run inference on your trained model

```bash
python -m src.infer --checkpoint checkpoints/03_dpo --system= --no-repeat-ngram-size 0
```

For a different country, prepare the new country scope and start a fresh CPT/SFT/DPO lineage. Archive existing training checkpoints first; the pipeline refuses to overwrite them by default. The released all-country adapters under `trained_models/` remain unchanged.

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

Measured runs with Qwen3.5-2B-Base on a single mid-range NVIDIA GPU with 12 GB of VRAM (Windows 11), BF16 LoRA rank 16, context length 512, microbatch size 1 and gradient accumulation 8 (effective batch size 8).

### 6.1 One country: France pilot

| Stage | Train / validation | Epochs | Elapsed | Peak reserved VRAM |
|---|---:|---:|---:|---:|
| CPT | 39 / 4 packed sequences | 1 | 3m | 5.6 GiB |
| SFT | 1,240 / 85 | 3 | 3h 30m | 5.6 GiB |
| DPO | 243 / 17 pairs | 1 | 20m | 6.9 GiB |
| **Total (sum of measured stages)** | | | **~3h 53m** | **6.9 GiB** |

These were individual measured France pilot runs, not an end-to-end benchmark of the one-epoch command in Section 4. SFT selected epoch 1 by validation loss in the recorded three-epoch run. Other countries have different dataset sizes and may train faster or slower.

### 6.2 All 194 countries

The complete pipeline ran with one epoch per stage.

| Stage | Train / validation | Epochs | Elapsed | Peak allocated | Peak reserved |
|---|---:|---:|---:|---:|---:|
| CPT | 5,585 / 604 packed sequences | 1 | 6h 50m 20s | 5.23 GiB | 5.61 GiB |
| SFT | 24,926 / 2,018 | 1 | 25h 05m 06s | 4.77 GiB | 14.49 GiB |
| DPO | 17,220 / 1,363 pairs | 1 | 25h 34m 55s | 5.55 GiB | 14.72 GiB |
| **Total pipeline** | | | **57h 32m 11s** | **5.55 GiB max** | **14.72 GiB max** |

Total elapsed includes data preparation and other pipeline overhead. The final checkpoint comparison was skipped, but initial and final validation ran for every training stage. SFT and DPO together account for approximately 88% of the total runtime.

**Memory measurement:** allocated and reserved are PyTorch CUDA allocator high-water marks, not whole-device physical VRAM measurements. The SFT and DPO reserved peaks exceed the GPU's physical 12 GiB capacity. Windows shared-memory fallback or allocator accounting may explain this, but the reports do not establish the cause or its impact on runtime. Do not interpret the reserved peaks as a minimum physical VRAM requirement.

For 2B inference, plan for around 8 GiB VRAM or 16 GiB system RAM on CPU. These are estimates, not measured minima. The 0.8B alternative has not been benchmarked here.

## 7. Train all countries (optional, expensive)

The committed [geography dataset](geography/dataset/README.md) covers all 194 entries in the country index.

| Stage | Train | Validation |
|---|---:|---:|
| CPT source passages (packed during training) | 21,682 | 2,369 |
| SFT | 24,926 | 2,018 |
| DPO | 17,220 | 1,363 |

There are also 1,209 evaluation prompts. Most non-France examples were generated deterministically from the committed sources; their quality and diversity are not equivalent to the curated France pilot. See [dataset documentation](geography/dataset/README.md).

Full-world training completed successfully in **57h 32m** on a mid-range NVIDIA GPU with 12 GB of VRAM; see Section 6 for measured time and memory and Section 3 for the resulting SFT and DPO checkpoints. Retraining is optional.

### Cost illustration

At the measured runtime of approximately 57.5 hours, the following are illustrative costs, not measured electricity consumption or current cloud quotes.

| Execution scenario | Assumed rate | Estimated cost |
|---|---|---:|
| Existing local PC | 250–350 W whole-system average, €0.25/kWh | €3.60–€5.04 electricity |
| Rented GPU at comparable effective throughput | $0.30–$0.80 per GPU-hour | $17–$46 compute |

Cloud storage, taxes, setup time and data transfer are excluded. A different GPU, model size or number of epochs requires a new runtime estimate.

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

## Licensing

This is a multi-license repository:

| Component | License |
|---|---|
| Original source code and documentation | MIT - [LICENSE](LICENSE) |
| Qwen3.5 Base models and bundled tokenizer assets | Apache-2.0 (upstream) |
| Distributed SFT and DPO LoRA adapters | Apache-2.0, to the extent of the project author's rights; see the license and notice accompanying each adapter |
| Wikipedia text and copyrightable adaptations | CC BY-SA 4.0 |
| Wikidata structured data | CC0 |

See [THIRD_PARTY_LICENSES.md](THIRD_PARTY_LICENSES.md) for attribution, upstream terms and licensing limitations. The independently published FMg has its own license. No license grant here overrides third-party rights, including any applicable ShareAlike obligations.
