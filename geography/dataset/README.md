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
