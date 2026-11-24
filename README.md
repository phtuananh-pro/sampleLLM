# sampleLLM — Funny Geography Chatbot

**An educational, from-scratch language-model pipeline for [Part V of Frontier Models](https://frontiermodels.guide).**

The objective is to observe **three different learned checkpoints** using the *same model architecture and tokenizer*:

```text
Canonical geography facts (Wikidata, pinned and reviewed)
             |
             +--> [future] generated geography prose --+
             |                                         |
             |                                 FineWeb-Edu English text
             |                                         |
             |                      corpus + tokenizer + random tiny Llama
             |                                         |
             |                                   01_base (pretraining)
             |
             +--> [future] geography question/answer demonstrations
             |                                         |
             |                                   02_sft (Q&A behavior)
             |
             +--> [future] ranked correct answers:
                       chosen = accurate + gently funny
                       rejected = accurate + plain
                                                       |
                                                 03_dpo (style preference)
                                                       |
                                                direct chatbot inference
```

**The educational experiment:** Pretraining learns language patterns and limited geography facts; SFT teaches question-answer behavior; DPO *attempts* to prefer playful wording without sacrificing correctness. DPO is not a substitute for learning facts, and improvement must be measured rather than assumed.

This is **not** a pretrained, production-grade factual assistant. Small from-scratch models can hallucinate, confuse facts, and fail even on common capitals. There is **no retrieval, RAG, external search, tools, or agent runtime**: the aim is to study *learned weights*.

## Current status — Base data preparation ready (read this first)

**The reviewed country source is now committed. Base pretraining corpus generation is implemented; SFT/DPO/evaluation generators are not yet implemented.** Prepare the Base corpus first, inspect its manifests, and do not launch the full Base → SFT → DPO pipeline yet.

### Canonical source history (already completed)

1. Read **[geography/source/README.md](geography/source/README.md)**, including its scope, schema, extraction guidance and tricky-country policy.
2. Run `python scripts/fetch_geography_source.py` to create candidate files, then review and correct them using the source README. Promote the reviewed candidates to `geography/source/countries.jsonl`, sorted by `iso_alpha2`. Use one documented Wikidata extraction, not handwritten questions or conflicting fact sources.
3. Run `python scripts/validate_geography_source.py --skip-provenance --print-sha256` and copy the printed SHA-256.
4. Add `geography/source/provenance.json` using the exact SHA-256 and source/query/scope details.
5. Run `python scripts/validate_geography_source.py`. Review the count and any country/capital/continent exceptions.
6. Commit **only the canonical source and provenance** to this branch. The Base preparation stage now generates geography prose and mixes it with FineWeb-Edu. SFT, DPO and held-out evaluation generation remain later milestones.

You **do not** have to use a Python environment or download ML packages for source validation: the validator uses only the Python standard library. See the separate source README for concrete JSONL examples and an extraction query.

## Repository scope

| Code | Why it is here |
|---|---|
| `src/train_tokenizer.py` | Train one byte-level BPE tokenizer for the entire learned lineage |
| `src/model.py`, `configs/` | Instantiate a small **randomly initialized** decoder-only Llama |
| `src/pretrain.py` | Causal next-token pretraining |
| `src/posttrain_sft.py` | Supervised fine-tuning with assistant-completion loss |
| `src/posttrain_dpo.py` | DPO with an explicit **frozen SFT reference** and trainable policy |
| `src/infer.py` | Fixed-weight Base completion or SFT/DPO chatbot |
| `src/compare_stages.py`, `src/eval_*_probe.py` | Compare outputs and training diagnostics; not autonomous correctness judges |
| `scripts/validate_geography_source.py` | Validate the canonical fact file and its fingerprint |
| `scripts/prepare_base_public.py` | Download and pin a bounded FineWeb-Edu subset |\n| `scripts/build_geography_prose.py` | Render deterministic prose from the canonical country facts |\n| `scripts/build_base_dataset.py` | Mix FineWeb-Edu and geography prose with EOS document boundaries |
| `scripts/validate_datasets.py` | Validate the future pretraining, SFT, DPO and held-out splits |
| `scripts/run_pipeline.py` | Reuse the working checkpoint-lineage training orchestrator |
| `scripts/run_smoke_pipeline.ps1` / `.sh` | CPU mechanics check **once the generated datasets exist** |

The project intentionally does not reuse the code or checkpoints in `sampleGPT` or `sampleJokesGPT`: those illustrate Part IV, while this repository makes the **Part V pretraining/post-training lifecycle** explicit.

## Stage Base — prepare Geography + FineWeb-Edu (implemented)

**Goal:** create a deterministic mixed **next-token pretraining corpus**, not Q&A or DPO labels.

The script `scripts/prepare_base_data.py` orchestrates four steps:

1. Read and verify `geography/source/countries.jsonl` against `provenance.json`.
2. Fetch a bounded, revision-pinned FineWeb-Edu English subset (or reuse the cached one). The existing script also creates a temporary **accounting-only tokenizer**.
3. Generate multiple prose phrasings of country/capital/continent facts using `scripts/build_geography_prose.py`, with distinct train/validation templates.
4. Mix FineWeb + geography prose, add one `<|eos|>` per source document, write manifests, and validate the result.

### A. Prepare a tiny data pilot first

In the repository root, with Python dependencies installed:

```powershell
python scripts/validate_geography_source.py
python scripts/prepare_base_data.py --profile test
python scripts/validate_datasets.py base
```

**Expected outputs (generated locally, ignored by Git):**

```text
data/base/
  public/fineweb_train.jsonl
  public/fineweb_validation.jsonl
  public/source_manifest.json
  accounting_tokenizer/
  geography_train.jsonl
  geography_validation.jsonl
  geography_manifest.json
  train.txt
  validation.txt
  dataset_manifest.json
```

`test` downloads approximately **8,000 FineWeb training accounting tokens** and **1,000 validation tokens**. It generates two training prose patterns and one validation pattern per country, but the mixed pilot only samples a fraction of those geography records to reach the target mix. This is an **input/pipeline check**, not a useful pretrained model.

Inspect `data/base/geography_train.jsonl` and `data/base/dataset_manifest.json` before training. Training and validation prose use **the same countries/facts**, but different wording: validation loss cannot measure unseen-country factual generalization.

### B. Prepare the full Base corpus

```powershell
python scripts/prepare_base_data.py --profile full
python scripts/validate_datasets.py base
```

The pinned FineWeb collector targets **95 million training accounting tokens** and **1 million validation tokens**; the mixer targets **10% geography tokens** (configurable via `--geography-share`). Because the factual source contains only 194 countries, hitting 10% may require **many repetitions of the geography prose**. Inspect `geography_share_realized`, token totals and duplication before GPU training: repeated synthetic sentences are not new knowledge and can cause overfitting.

To change the mix:

```powershell
python scripts/prepare_base_data.py --profile full --geography-share 0.05
```

To regenerate local datasets intentionally after changing the canonical source or generator:

```powershell
python scripts/prepare_base_data.py --profile full --force
```

This only regenerates datasets; it does **not** overwrite existing learned checkpoints. Do not switch a previous `test` model run onto a new full corpus without starting a fresh Base checkpoint.

### C. Pretraining (only after reviewing the corpus)

When you decide to train Base, create **one tokenizer** and use it for all subsequent learned stages:

```powershell
python -m src.train_tokenizer --input data/base/train.txt --output tokenizer --vocab-size 4096 --model-max-length 1024
python -m src.pretrain --config configs/tiny_llama.json --tokenizer tokenizer --train-data data/base/train.txt --validation-data data/base/validation.txt --output checkpoints/01_base --device auto
```

Your RTX 3060 12 GB can be selected by `--device auto` if CUDA is configured. **Start with a bounded pilot**, not a 95M-token full run. For a tiny mechanics-only GPU run use separate paths and a limited step count, for example:

```powershell
python -m src.train_tokenizer --input data/base/train.txt --output tokenizer_pilot --vocab-size 4096 --model-max-length 1024
python -m src.pretrain --config configs/tiny_llama.json --tokenizer tokenizer_pilot --train-data data/base/train.txt --validation-data data/base/validation.txt --output checkpoints/base_pilot --max-steps 10 --batch-size 2 --device auto
```

**Do not reuse `tokenizer_pilot` as the final lineage tokenizer by accident.** The main Base output should be `checkpoints/01_base` only when using your selected final dataset/tokenizer.

### Why no LLM/API is used for generating prose

These texts are controlled variations of recorded facts. LLM-generated biographies or jokes in Base could introduce hallucinated geography knowledge and complicate reproducibility. SFT will teach Q&A, and DPO will change the chosen vs rejected answer preferences, after these datasets are separately generated and checked.

## Dataset contracts

The **canonical source is not itself training data**. Base generation is ready; SFT/DPO and evaluation dataset generators remain future work:

| Stage | Future generated inputs (ignored by Git) | Purpose |
|---|---|---|
| Base **(implemented)** | `data/base/geography_train.jsonl`, `geography_validation.jsonl`, public FineWeb subset, `train.txt`, `validation.txt` | Diverse geography prose + general English for next-token prediction |
| SFT | `data/sft/train.jsonl`, `validation.jsonl` | Conversational prompt/completion pairs; mostly straightforward, some playful |
| DPO | `data/dpo/train.jsonl`, `validation.jsonl` | Same fact in both answers; chosen is accurate + witty, rejected accurate + plain |
| Evaluation | `data/eval/geography_eval.jsonl` | Held-out questions, explicit `training_use: false`, expected facts, human humor review |

**Important distinctions:** (1) One source-of-truth fact set does **not** imply the same prompt or answer string is used in training and evaluation. (2) Separate phrasing generalization from genuinely unseen-fact generalization. (3) Prevent SFT/DPO preference leakage into evaluation prompts. (4) Verify that both sides of DPO pairs are factually correct, otherwise any measured improvement confounds style with correctness. (5) Never claim automated humor scoring is objective.

Example planned SFT input:
```json
{"id":"sft-au-capital-001","prompt":[{"role":"user","content":"What is the capital of Australia?"}],"completion":[{"role":"assistant","content":"Canberra."}]}
```

Example planned DPO preference:
```json
{"id":"dpo-au-capital-001","prompt":[{"role":"user","content":"What is the capital of Australia?"}],"chosen":[{"role":"assistant","content":"Canberra! Sydney got the spotlight, but Canberra got the capital job."}],"rejected":[{"role":"assistant","content":"Canberra."}]}
```

These are **illustrations, not committed datasets**.

## Install (for the later training milestone)

Python 3.11+ and a suitable PyTorch installation are required. The pinned `requirements.txt` contains the existing tested dependency set; if a specific Torch/CUDA wheel is unavailable for your platform, install its compatible build according to the official PyTorch instructions before installing the rest.

PowerShell:
```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

Bash:
```bash
python -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
```

### Training and inference commands (only **after** all stage datasets exist)

```powershell
# Validate generated datasets before training
python scripts/validate_datasets.py all

# Keep the original Base -> SFT -> DPO pipeline and stage-specific outputs
python scripts/run_pipeline.py --stages all --profile full

# Or inspect checkpoints independently:
python -m src.infer --checkpoint checkpoints/01_base --mode completion --prompt "The capital of Australia is"
python -m src.infer --checkpoint checkpoints/02_sft --prompt "What is the capital of Australia?"
python -m src.infer --checkpoint checkpoints/03_dpo --prompt "What is the capital of Australia?"

python -m src.compare_stages --eval-data data/eval/geography_eval.jsonl
```

You can use `--device auto` for inference; NVIDIA CUDA is used when available, otherwise CPU. A **CPU smoke pipeline** will exercise one tiny update at each stage once dataset generators and smoke inputs are supplied:

```powershell
.\scripts\run_smoke_pipeline.ps1
```

```bash
bash scripts/run_smoke_pipeline.sh
```

**Never** interpret a smoke-test pass as proof of geographic accuracy or humor quality. A training pilot and dedicated evaluations follow the data-generation milestone.

## Experiment requirements

- Keep `01_base -> 02_sft -> 03_dpo` as separate, traceable checkpoints.
- Keep the tokenizer identical across checkpoints.
- Run matched factual accuracy tests on SFT **and** DPO; reject a comedy gain that significantly damages facts.
- Compare Base (raw completion), SFT (chat), and DPO (chat) without external facts in prompts.
- Record model size, source hashes, seeds, dataset split manifests, token budget, training steps, losses, and example responses.
- Respect the underlying corpus licenses and the scope/status decisions recorded in `provenance.json`.
- Do not overwrite trained checkpoints silently; the original lineage protections remain.

## License

The repository's code remains under [Apache-2.0](LICENSE). Third-party source datasets retain their own terms. Geography records are expected to originate from **Wikidata (CC0)** and the optional general-English corpus from **FineWeb-Edu (ODC-BY 1.0)**, subject to the original source and crawl terms. No Frontier Models book text or book-derived dataset is redistributed here.
