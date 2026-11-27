# Versioned geography training sources

This folder will hold **reviewed, committed** training examples, derived from
`geography/knowledge/`, separately from Git-ignored `data/` used by trainers.

Current initial asset: [DPO humor sources](dpo/humor/README.md), imported from
sampleJokesGPT for style research and future candidate curation.

**Status: source library, not a new trained DPO dataset.** The existing
`scripts/prepare_data.py` does not yet mix these jokes into its generated
geography preference pairs. This is intentional: unlike SFT text records,
a DPO example needs a justified `chosen` and `rejected` for the *same prompt*.
Only approved geography-grounded, coherent preference pairs should enter the
default DPO training corpus. No accuracy or humor improvement is claimed
from copying this source alone.

Planned source split: `cpt/`, `sft/`, `dpo/geography/`,
`dpo/humor/`, and `eval/`; freeze with provenance, deduplication,
review status, quality metrics and train/validation leakage guards.

## France factual SFT v3

`sft/FR.jsonl` replaces v2 with 1,240 train and 85 validation pairs. Each of the 260 original source-backed questions has five distinct formulations (one original and four manually authored English alternatives); five overview questions each have five formulations, all in train. There are 240 distinct train fact IDs and 17 validation fact IDs, disjoint across splits. The 16 existing held-out prompts are unchanged; they are prompt-held-out, not guaranteed fact-held-out. All completions equal the factual answer, with no intentional humor. Existing evidence, source revision and split membership are preserved, with new overview evidence from `geography/knowledge/articles/FR.md`. The dataset is AI-curated, not human-reviewed. Other countries, CPT and DPO remain unchanged.

## France SFT v4 / DPO v3

The earlier factual-only SFT v3 and DPO v2 are preserved in Git at commit `01a48ca91788c02baafff091c86fffa6ee6c982d`.
Post-DPO evaluation and manual inference indicated weak humor transfer despite improved preference margins against forced humor.

SFT v4 preserves all 1,325 original questions, factual answers, evidence and split assignments. Of the 1,240 training and 85 validation examples, 992 and 68 respectively append contextual humor; 248 and 17 remain factual-only. Sensitive subjects without approved quips remain factual. Humor varies across question formulations. The authored quip candidates are in `dataset_generation/fr_humor_v4.tsv` (pipe-delimited).

DPO v3 has 243/17 train/validation pairs. It prefers contextual humor over neutral responses (122/8), over forced humor (61/4), and factual answers over deliberately false answers (60/5). Factual contrasts are style-neutral; humor comparisons are designed to preserve the same facts. 119 of 130 neutral comparisons use a curated dry paraphrase; 87 of 130 have chosen/rejected word-count ratios between 0.8 and 1.25. These are word counts, not tokenizer counts.

Train and validation fact groups are disjoint across both stages. The separate 16-prompt evaluation set remains unchanged and prompt-held-out, with some factual overlap. CPT and original pretraining may also contain held-out facts.

See [structural audit](_reports/FR_sft_v4_dpo_v3.json) and [DPO audit](dpo/FR_audit.md). All new responses are AI-curated and require semantic/human review. Structural checks are not proof of factual or humor quality. Do not expand to other countries before evaluating the new France SFT and DPO checkpoints.

The DPO v3 coverage correction replaces 36 training pairs while retaining all 17 validation pairs and the preference counts. Every one of the eight country sections now has 30 or 31 training pairs, satisfying the existing generator coverage rule. The SFT v4 dataset is unchanged.
