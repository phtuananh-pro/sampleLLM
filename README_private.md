# sampleLLM — Maintainer notes (README_private.md)

**Internal working guide.** The public [README.md](README.md) is the canonical reader-facing install/prepare/train/infer document. This file records curation, experimental controls, and recovery procedures. It is intentionally in Git *for this commit*; see the final section on making it local-only.

## 1. Install / environment

Use the repo-specific `.venv`, not a sibling project environment:

```powershell
py -3.12 -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
python -c "import sys,torch,transformers,peft,trl; print(sys.executable); print(torch.cuda.is_available())"
```

Target GPU **RTX 3060 12 GB**. Default sequence cap **512**, microbatch **1**, accumulation **8**, rank **16**, BF16 when GPU supports it or FP16 otherwise; no QLoRA dependency. Confirm local peak VRAM with a 3-step pilot before any full training. CUDA/PyTorch wheel compatibility is environment-dependent; not verified remotely.

## 2. Prepare datasets

You have already committed the **194-country** knowledge snapshot. A reader must NEVER run source-generation tools.

```powershell
python scripts/prepare_data.py --profile test
python scripts/validate_datasets.py all
python scripts/prepare_data.py --profile full
```

Derived data is Git-ignored under `data/`. CPT uses **distinct Wikipedia article paragraphs**. SFT and DPO reuse **source-grounded country facts/introductions**; no AI-generated answers and no fictional facts from a second source. DPO preference pairs differ only in style (selected = same factual answer plus a small joke). Eval questions use different phrasing, **not unseen countries/facts**.

**New committed humor source:** `geography/dataset/dpo/humor/` contains 1,440 English joke records + topic taxonomy copied verbatim from sampleJokesGPT, with upstream MIT license/provenance and candidate external datasets documented in `README.md`. **Not yet used by training.** Convert only reviewed, geography-relevant, context-sensitive humor examples into actual `prompt/chosen/rejected` records. Keep pure joke requests separate from factual geography prompts; don't bias a geography assistant to answer every fact question with an unrelated joke.

Review a sample of each: `data/cpt/train.txt`, `data/sft/train.jsonl`, `data/dpo/train.jsonl`, `data/eval/geography_eval.jsonl`. For final training, audit correctness of multi-capital countries, cross-continental classifications, article text quality, and selected/rejected style quality. The current generator is a teaching baseline, not a validated humor benchmark.

### Maintainer-only source regeneration

See [geography_generation/README.md](geography_generation/README.md). These tools **only download/validate Wikipedia articles using the committed country index**, which is never automatically regenerated.

```powershell
python -m pip install -r geography_generation/requirements.txt
python geography_generation/validate_geography_source.py
python geography_generation/validate_wikipedia_knowledge.py

# Only if deliberately refreshing the knowledge snapshot:
python geography_generation/fetch_wikipedia_knowledge.py --force
python geography_generation/validate_wikipedia_knowledge.py
git diff --stat geography/knowledge
```

Inspect article diffs and `geography/knowledge/manifest.json` before committing. Preserve CC BY-SA 4.0 attribution, historical revision URLs and SHA-256 values; changed source must regenerate derived datasets. `geography/source/countries.jsonl` and `provenance.json` are **fixed inputs**. The original Wikidata extractor was removed intentionally.

## 3. Training / staged experiment

Selected upstream model: [Qwen/Qwen3-0.6B-Base](https://huggingface.co/Qwen/Qwen3-0.6B-Base), **not Instruct**. It is downloaded once with its exact upstream commit SHA and unchanged tokenizer:

```powershell
python -m src.download_pretrained
```

Before allocating full GPU time, run an isolated CPT test:

```powershell
python -m src.train --stage cpt --output checkpoints/01_cpt_pilot --max-steps 3 --log-steps 1 --context-length 512 --batch-size 1 --device cuda
```

If successful and datasets reviewed, run `python scripts/run_pipeline.py --stages all --profile full --device cuda`. Or use `python -m src.train --stage cpt`, then `sft`, then `dpo` separately.

Checkpoint lineage:

| Stage | Frozen artifact | Learned artifact | Learning signal |
|---|---|---|---|
| `00_pretrained` | Qwen3-0.6B-Base checkpoint and native tokenizer | None in this repo | Already pretrained externally |
| `01_cpt` | Qwen backbone | Cumulative LoRA adapter | Geography next-token loss |
| `02_sft` | Same backbone | Updated CPT LoRA adapter (new snapshot) | Grounded assistant completion loss |
| `03_dpo` | Same backbone + frozen named `reference` SFT adapter | Updated policy LoRA adapter | Chosen/rejected reference-relative margin |

All three trained adapters use the **same rank/targets/tokenizer**. DPO uses **two tiny named adapters attached to one Qwen backbone**, avoiding a second large reference model. The SFT reference is frozen and must not be updated by optimizer steps. **With pinned TRL 1.14.1**, `DPOTrainer` automatically clones the loaded PEFT `default` adapter into `ref` (on the same backbone) when `ref_model=None`. Do not pass `model_adapter_name` or `ref_adapter_name` to `DPOConfig`: those keywords are unsupported in this version. Training checks that `ref` is frozen and initially identical to `default` before updates.

By default, a checkpoint collision is rejected **in pipeline preflight**, before wasting time on earlier stages. A deliberate `--overwrite-checkpoints` permits replacement of only selected stages. `src.train --overwrite-checkpoint` is the corresponding single-stage flag. Existing output remains untouched throughout training; a validated new adapter is saved under `.pending-<stage>`, then the old output is renamed `<stage>.backup-YYYYMMDD_HHMMSS` and the new directory is published. Backups are retained, with restoration attempted if publishing fails.

Example for a **completed CPT and SFT with an old `03_dpo` directory**:

```powershell
python scripts/run_pipeline.py --stages dpo --profile full --device cuda --overwrite-checkpoints
```

This does not retrain CPT or SFT. In PowerShell wrapper form:

```powershell
.\scripts\run_pipeline.ps1 -Stages dpo -Profile full -OverwriteCheckpoints
```

**Do not use `--stages all --overwrite-checkpoints` unless you intend to retrain CPT and SFT.** Also note that `.trainer-03_dpo` or `.pending-03_dpo` left by an incomplete prior run still blocks launch; inspect it and remove it deliberately, never automatically.

**Quality gates:** report CPT and SFT/DPO initial/final eval loss, train loss, global optimizer steps, frozen reference parameters, factual accuracy on held-out prompts, and manual joke preference. Stronger DPO style with worse facts is not success. Also compare original Base → SFT without CPT in a later controlled ablation to isolate CPT's true contribution.

## 4. Inference

```powershell
python -m src.infer --checkpoint checkpoints/00_pretrained --mode completion --prompt "Japan is located"
python -m src.infer --checkpoint checkpoints/01_cpt --mode completion --prompt "Japan is located"
python -m src.infer --checkpoint checkpoints/02_sft --prompt "What is the capital of Japan?"
python -m src.infer --checkpoint checkpoints/03_dpo --prompt "What is the capital of Japan?"
python -m src.compare_stages --max-prompts 10 --device cuda
```

No runtime retrieval is used. Inference fixes weights; it does not memorize a conversation unless history is explicitly provided. The SFT/DPO chat template must be the **original Qwen model's** template (not the old custom educational tokenizer tokens).

## 5. Educational contract with FMg Part V

Read [Part V: LLMs in Reality](https://frontiermodels.guide/) in the frozen FMg v7.7.7 source. The code illustrates:

- **Chapters V.2–V.4:** curated text and data lineage; distinct source vs training distribution; our tiny fixed geography scope does not represent a general-purpose pretraining mixture
- **Chapter V.5 §16:** continued pretraining changes a *selected, already-trained* checkpoint; domain specialization competes with forgetting and capability imbalance
- **Chapter V.6:** post-training reshapes assistant response probabilities. SFT optimizes assistant completions; §9 DPO uses policy and **frozen SFT reference**; §18 LoRA updates low-rank factors rather than frozen backbone weights
- **Chapter V.7:** treat evaluation as a decision gate, not a final ceremony
- **Chapters V.8–V.9:** fixed-weight inference and separately identifiable model artifacts (upstream weights, adapters, tokenizer and training manifests)

This repo does **not** teach training-from-scratch mechanisms (covered by `sampleGPT`/`sampleJokesGPT`) or retrieval/agent execution (covered by `sampleFMgLLM`). Do not imply that CPT necessarily adds factual knowledge or that toy DPO preferences prove genuine humor.

## 6. Script arguments / defaults and maintenance

| Command | Important options |
|---|---|
| `python scripts/prepare_data.py` | `--profile test\|full`; `--seed`; `--force` |
| `python -m src.download_pretrained` | `--revision main\|SHA`; `--output checkpoints/00_pretrained` |
| `python -m src.train` | `--stage cpt\|sft\|dpo`, `--checkpoint`, `--output`, `--train-data`, `--validation-data` |
| `src.train` optimizer | `--learning-rate` (CPT 1e-4, SFT 2e-4, DPO 5e-6), `--epochs 1`, `--max-steps -1`, `--weight-decay 0.01`, `--seed 42` |
| `src.train` GPU | `--device auto\|cuda\|cpu`, `--context-length 512`, `--batch-size 1`, `--eval-batch-size 1`, `--gradient-accumulation-steps 8` |
| `src.train` LoRA | CPT `--lora-rank 16`, `--lora-alpha 32`, `--lora-dropout 0.05`; DPO `--beta 0.1` |
| `src.train` diagnostics / overwrite | `--log-steps 25`, `--disable-tqdm`, `--max-train-examples`, `--max-eval-examples`; `--overwrite-checkpoint` |
| `python scripts/run_pipeline.py` | `--stages`, `--profile`, `--device`, `--max-steps`, `--log-steps`, `--context-length`, `--force-data`, `--skip-compare`, `--overwrite-checkpoints` |
| `python -m src.infer` | `--checkpoint`, `--mode auto\|completion\|chat`, `--prompt`, `--system`, `--max-new-tokens 100`, `--temperature 0`, `--device`, `--show-context-text` |
| `python -m src.compare_stages` | `--pretrained`, `--cpt`, `--sft`, `--assistant`, `--eval-data`, `--max-prompts`, `--max-new-tokens`, `--device` |

### Private-file handling

`README_private.md` is created as a **tracked file** in this branch because you requested it in the repository now. Adding it to `.gitignore` later **does not untrack an already committed file**. To keep future changes local while removing it from the *public* tree:

```powershell
git rm --cached README_private.md
Add-Content .gitignore 'README_private.md'
git commit -m "docs: stop tracking private maintainer notes"
```

**Do not put passwords, private tokens or personal secrets into a file that is or has been committed.** Removing from future commits does not erase its Git history. 
