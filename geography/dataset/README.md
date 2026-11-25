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
