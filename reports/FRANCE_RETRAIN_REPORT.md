# France-only geography retrain

Date: 2026-11-25  
Pipeline: `python scripts/run_pipeline.py --profile full --countries FR --stages all --device cuda --skip-compare --overwrite-checkpoints`

## Findings

The Qwen3 tokenizer configured `eos_token_id=151643` (`<|endoftext|>`), while the assistant chat template closes an answer with `151645` (`<|im_end|>`). Inference passed only the tokenizer EOS to `generate()`, so it could continue past a valid assistant turn. Generation now stops on either token, and records which stop token ended the answer.

The stop-token mismatch was not the only cause. Before retraining, both existing SFT and DPO checkpoints repeated clauses on all five requested prompts, reached 100 generated tokens, and did not emit either stop token. The France source audit found no duplicate CPT passages or duplicate SFT completion bodies. The trained checkpoints therefore also have a learned repetition and answer-quality problem.

Training formatting checks confirmed that Qwen's chat template adds `<|im_end|>` to SFT, chosen DPO, and rejected DPO answers. TRL's SFT completion mask supervises the suffix after the prompt; all France completions included the end marker in that suffix and fit within the 512-token cap. Validation rejects prompt-prefix mismatches, missing end markers, and any example that would be truncated. DPO chosen and rejected answers use the same conversational template and termination semantics. CPT packs only full fixed-size token blocks, adds no padding, and drops the incomplete remainder; the France source text contains no literal tokenizer EOS IDs to be masked as padding.

The previous full run used SFT learning rate `2e-4` and showed severe repetition plus weak DPO validation. For the smaller France-only SFT corpus, this run used `5e-5`; CPT (`1e-4`) and DPO (`5e-6`, beta `0.1`) settings were unchanged. The SFT config keeps the original `<|endoftext|>` tokenizer metadata; setting TRL's `eos_token` to `<|im_end|>` altered that metadata and failed the tokenizer-lineage guard, so that change was reverted. The actual chat template already supplies `<|im_end|>`.

## France data

All prepared records and manifests are FR-only and were read from the existing curated files under `geography/dataset/`. No source knowledge or other countries' curated datasets were modified.

| Stage | Train | Validation | Training examples after tokenization |
|---|---:|---:|---:|
| CPT | 167 passages | 16 passages | 39 blocks (4 validation blocks) |
| SFT | 243 records | 17 records | 243 |
| DPO | 243 pairs | 17 pairs | 243 |
| Held-out prompts | 16 | — | — |

France SFT/DPO training covers all eight H2 sections and all 37 represented H3 subsections. Train and validation IDs match the curated source partitions; prompts do not overlap between those splits. Counts, schemas, country scope, source fingerprints, end markers, and context truncation were validated before training. CPT cache identity now uses the input file content hash, preventing reuse of earlier multi-country packed data.

## Training results

The successful pipeline report is [run_pipeline_2026-11-25_17-45-31.md](run_pipeline_2026-11-25_17-45-31.md). It records hardware, stage elapsed time, optimizer time, metrics, commands, and checkpoint paths. Full generation evaluation and stage comparison were skipped.

| Stage | Stage elapsed | Optimizer time | Steps | Train loss | Validation loss (initial → final) | Checkpoint |
|---|---:|---:|---:|---:|---:|---|
| CPT | 1m05s | 36.5s | 5 | 2.2640 | 2.4433 → 2.4092 | `checkpoints/01_cpt` |
| SFT | 5m17s | 245.3s | 31 | 4.1660 | 6.0690 → 4.2129 | `checkpoints/02_sft` |
| DPO | 6m09s | 316.4s | 31 | 0.5687 | 0.6931 → 0.7661 | `checkpoints/03_dpo` |

Prior checkpoints were archived by the pipeline. The original CPT adapter is `01_cpt.backup-20261125_173913`; the next France CPT adapter, replaced on the final run, is `01_cpt.backup-20261125_174706`. Existing SFT and DPO adapters are `02_sft.backup-20261125_175222` and `03_dpo.backup-20261125_175833`. The original pinned pretrained Qwen3 base and cumulative LoRA lineage were preserved. DPO's final validation reward accuracy was 0.353 with reward margin -0.106, indicating that its training loss improvement did not carry over to preference validation.

## Inference smoke test

The SFT and DPO checkpoints were each run on the five requested prompts with an 80-token cap, the chatbot system prompt, and a configurable trigram repeat guard. The guard is enabled by default because both old checkpoints visibly looped; use `--no-repeat-ngram-size 0` to disable it. The separate `--repetition-penalty` option defaults to `1.0` (off).

Representative results:

- **SFT, capital:** “capital is paris. lively city. lively. lively.” It stopped on `<|endoftext|>` after 19 tokens.
- **DPO, population:** “The population of France is approximately 67 million people. lively. lively.” It stopped on `<|endoftext|>` after 19 tokens.
- **SFT, French Revolution:** began with an answer but gave the end date as 1804 and later generated an unrelated 1989–1990 revolution claim; it reached the 80-token cap.
- **DPO, language:** emitted arrow and multilingual token fragments after “french.” and reached the cap.
- Humor responses described Paris but did not produce a reliable relevant joke.

The inference fix and repeat guard reduce some loops and some short answers now end before the cap, but the requested quality acceptance is **not met**: several prompts still hit the cap or contain filler, foreign-token artifacts, or factual errors. This run is a completed France-only training workflow, not a quality-qualified chatbot release.

## Tests

`pytest -q`: **55 passed, 9 skipped**. Regression coverage includes Qwen3 end-of-turn stopping, optional repetition controls, completion termination masking, truncation rejection, CPT fixed-block packing and stale-cache invalidation, France-only selection, and checkpoint/pipeline behavior. The data validator passed for CPT, SFT, DPO, and held-out evaluation. No full geography evaluator was run.

## Next experiment

Build a smaller, human-reviewed France SFT/DPO set with concise, varied completions. Keep both chosen and rejected DPO answers factually correct and differ them only by response style or humor quality. First compare the current SFT and DPO checkpoints on a handful of reviewed prompts; only then tune the SFT update size or DPO beta. The current run's negative DPO validation margin argues against another DPO pass on the same preference pairs.
