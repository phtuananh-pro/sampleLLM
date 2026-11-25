# Geography chatbot training report

**Status: all training stages completed; held-out evaluation completed; remaining evaluation stopped at the user's request.** CPT, SFT and DPO produced checkpoints on CUDA. The evaluator completed all 48 held-out prompts across pretrained, CPT, SFT and DPO. The user then asked to stop it while it was processing the 51 SFT-validation prompts. Therefore SFT-validation generation and DPO preference scoring were not completed. The results below do not establish the chatbot's factual accuracy or humor quality; the completed lexical diagnostics and sample review indicate severe quality problems after SFT/DPO.

## Repository

- Branch: `feat/funny-geography-llm`
- Starting commit: `e2f67add391e9ccf94c23ace512cdf5ffee0654e`.
- Final code commit currently pushed: `dde60ff` (UTF-8 output for the comparison/evaluation paths). Earlier pushed fixes: `76689f8` (clearer source-hash validation error), `21d8e8b` (Windows UTF-8 output), plus upstream pilot-preparation and evaluation changes `9327ab1` and `7796de4`.
- This report is local and uncommitted. Training data, checkpoints, logs, and virtual environments are ignored by Git.

## Hardware and software

- OS: Windows 10.0.26300; CPU: Intel64 Family 6 Model 63.
- GPU: NVIDIA GeForce RTX 3060, 12,288 MiB VRAM. Maximum sampled use during training was 7,274 MiB (not an instrumented peak); no out-of-memory errors occurred.
- Fresh isolated environment: `.venv-training`, Python 3.14.6. Python 3.12 was unavailable; the repository recommends 3.12.
- PyTorch 2.15.0+cu132, Transformers 5.12.1, TRL 1.14.1, PEFT 0.22.0, Datasets 5.0.0.
- CUDA detection and a 512×512 CUDA matrix multiplication passed. All training commands used `--device cuda`; no CPU fallback was used.

## Dataset preparation and validation

Command: `.venv-training\Scripts\python.exe scripts/prepare_data.py --profile full`

| Dataset | Requested train | Requested validation | Prepared train | Prepared validation | Result |
|---|---:|---:|---:|---:|---|
| CPT | 446 | 43 | 446 | 43 | Pass |
| SFT | 730 | 51 | 730 | 51 | Pass |
| DPO | 730 | 51 | 730 | 51 | Pass |
| Evaluation | 48 | — | 48 | — | Pass |

Only France (FR), Vietnam (VN), and the USA (US) are included. Raw curated IDs in each train/validation split match the prepared partitions exactly. SFT/DPO have at least 30 training pairs in every substantive H2 section; all substantive H3 subsections are represented (France 37/37, USA 35/35, Vietnam 30/30; Vietnam’s “Free content” attribution heading is non-substantive). Evaluation has 16 prompts per country. Dataset schemas, row counts, source revision and SHA fingerprints, manifests, and held-out prompt leakage checks passed. The preparation path consumed the curated files under `geography/dataset/`; it did not regenerate or replace them from the generic 194-country corpus.

The repository validator passed, as did an additional audit comparing raw split IDs to prepared IDs, verifying per-file hashes, country scope, section counts, H3 coverage, and evaluation-prompt separation.

## Regression checks

- Full Python suite after the final code changes: **47 passed, 9 skipped**.
- `node --test dataset_generation/test_generation.mjs`: **3 passed**.
- `.venv-training\Scripts\python.exe scripts/validate_datasets.py all`: passed.
- A Windows CP1252 console error interrupted the first comparison attempt when generated output contained emoji. The shared comparison function now switches to UTF-8; the regression test passes, and the comparison succeeded on retry without retraining.

## Training configuration and metrics

All stages used one epoch, batch size 1, gradient accumulation 8, 512-token context, LoRA rank 16/alpha 32, weight decay 0.01, and the frozen Qwen3-0.6B-Base backbone. No user-requested training hyperparameters were changed.

| Stage | Learning rate | Steps | Training runtime | Stage elapsed | Initial validation loss | Final validation loss |
|---|---:|---:|---:|---:|---:|---:|
| CPT | 1e-4 | 14 | 1m53s | 2m31s | 2.4991 | 2.4064 |
| SFT | 2e-4 | 92 | 12m48s | 13m48s | 5.9040 | 3.2536 |
| DPO | 5e-6, beta 0.1 | 92 | 16m26s | 18m00s | 0.6931 | 0.6663 |

Total optimizer training time was about **31m07s**; combined stage time including evaluation, publication and archival was **34m19s**. DPO training reward accuracy/margin reached 0.823/1.590, but validation reward accuracy/margin were only 0.314/0.292. Loss improvements alone are not evidence of better chatbot quality.

## Checkpoints and lineage

- `checkpoints/00_pretrained`: 1,203,628,154 bytes; reused pinned `Qwen/Qwen3-0.6B-Base` revision `da87bfb608c14b7cf20ba1ce41287e8de496c0cd`.
- `checkpoints/01_cpt`: 51,858,807 bytes; parent `../00_pretrained`.
- `checkpoints/02_sft`: 51,859,239 bytes; parent `../01_cpt`.
- `checkpoints/03_dpo`: 51,860,653 bytes; parent `../02_sft`.
- Previous checkpoints were preserved by the pipeline’s archive mechanism: `01_cpt.backup-20261125_141325`, `02_sft.backup-20261125_142713`, and `03_dpo.backup-20261125_144513`.
- `validate_lineage` passed. All four states have the same tokenizer fingerprint (`a7d8a8e…44b85a7`). Stage manifests identify cumulative parent checkpoints. Only LoRA parameters were trainable (10,092,544 vs. about 606 million backbone parameters); DPO records `reference_trainable_parameters: 0` and `reference_frozen: true`.

## Output comparison and current quality findings

The first 10 prompts were compared across pretrained, CPT, SFT and DPO on CUDA. The simple expected-string heuristic reported matches for 0/10 pretrained, 0/10 CPT, 1/10 SFT and 0/10 DPO outputs; this can miss semantically correct answers and is not a factuality score.

The full held-out generation pass completed for 48 prompts (16 each for FR, VN and US) across all four checkpoints. Results are saved in `reports/geography_eval_full_20261125/report.json`; `human_review.csv` contains 192 reviewer rows (48 prompts × 4 checkpoints) with scoring fields left blank. The evaluator ran from approximately 15:15 to 16:34 local time. At the user's request, it was stopped during the next 51-prompt SFT-validation comparison; DPO validation preference scoring was not run. `pipeline_eval.log` preserves the console output. The evaluation command's default 160-token generation limit is unchanged.

| Stage | Held-out rows | Exact string match | Reference-token recall | Token F1 |
|---|---:|---:|---:|---:|
| Pretrained | 48 | 0.000 | 0.362 | 0.078 |
| CPT | 48 | 0.000 | 0.358 | 0.074 |
| SFT | 48 | 0.000 | 0.276 | 0.023 |
| DPO | 48 | 0.000 | 0.184 | 0.017 |

Exact string match is especially strict because the references are often short while model generations contain full paragraphs. Token recall/F1 are also crude lexical proxies, not factuality metrics. Still, both generally declined through SFT and DPO, and the actual generations show repetition, foreign-token contamination and hallucinations. By-country token F1 (pretrained / CPT / SFT / DPO) was France 0.099 / 0.078 / 0.024 / 0.018, Vietnam 0.065 / 0.070 / 0.024 / 0.018, and USA 0.070 / 0.074 / 0.020 / 0.016.

Representative outputs show that the chatbot quality goal is **not met**:

- **France:** asked which institution France helped establish after World War II for collective defence (reference: NATO), CPT invented “French Defence Forces,” SFT repeated that claim, and DPO answered “French Defence Council.” These are hallucinations.
- **USA:** asked about the Senate’s treaty role (reference: advice and consent to ratification), SFT claimed it negotiates treaties; DPO produced repeated “dóla” tokens. Both fail the question.
- **Vietnam:** asked about the hidden forest in Sơn Đoòng (reference: rainforest under a sinkhole with trees nearly 30 metres tall); CPT repeated that the forest and trees are hidden, SFT repeated “A forest that is not quite hidden,” and DPO emitted mostly stray multilingual tokens.

The completed held-out generations confirm that SFT and DPO often repeat phrases, prepend unrelated foreign tokens, or answer incorrectly. The evaluation demonstrates a completed training workflow, not a reliable or funny chatbot. Human scoring of factual accuracy, relevance, and humor is still required; the reviewer CSV is prepared but remains unscored. SFT-validation output and DPO preference validation remain incomplete because the evaluator was stopped at the user's request.

## Errors, fixes and run status

- Upstream commit `9327ab1` connected preparation to the curated FR/VN/US datasets and added count/coverage regression tests; the latest preparation and tests pass.
- Fixed a provenance SHA error message that failed an existing regression assertion (`76689f8`).
- Fixed CP1252 console output failure for Unicode/emoji in comparisons (`21d8e8b`, `dde60ff`); targeted and full regression suites pass.
- The original `run_pipeline.py --stages all ...` invocation completed all three stages and then returned failure because the comparison could not print Unicode. After the fix, the comparison was rerun directly against the completed checkpoints and passed. No training stage was repeated.
- The full evaluator completed the held-out set, wrote its JSON results, and was interrupted during SFT-validation generation at the user's explicit request. DPO validation preference scoring remains not run; no training was interrupted or repeated.

## Commands

```powershell
.\.venv-training\Scripts\python.exe scripts/prepare_data.py --profile full
.\.venv-training\Scripts\python.exe scripts/validate_datasets.py all
.\.venv-training\Scripts\python.exe scripts/run_pipeline.py --stages all --profile full --device cuda --overwrite-checkpoints
.\.venv-training\Scripts\python.exe -m src.compare_stages --max-prompts 10 --device cuda
# To resume the unfinished evaluation (held-out data will be generated again):
.\.venv-training\Scripts\python.exe -m src.eval_geography --device cuda --output reports/geography_eval_full_20261125
```

The interactive chatbot can be launched with:

```powershell
.\.venv-training\Scripts\python.exe -m src.infer --checkpoint checkpoints/03_dpo --device cuda
```
