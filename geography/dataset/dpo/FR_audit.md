# France DPO v2 audit

Structural review of all 260 committed pairs; not human semantic certification.

| Preference | Train | Validation |
|---|---:|---:|
| factual_accuracy | 6 | 1 |
| contextual_humor | 67 | 16 |
| avoid_forced_humor | 170 | 0 |

- Duplicate prompts: 0
- Identical chosen/rejected: 0
- All pairs require semantic review before claiming factual or humor quality.
- Avoid-forced-humor dominates; factual contrasts are scarce. Preference type is not a factual accuracy label.
- Raw humor library is not training data.
- Preserve the original dataset for a controlled baseline; do not rebalance without a measured reason.
- Evaluate held-out preference margins and factual answers separately. SFT holdout facts may occur in DPO; do not claim unseen-fact generalization.

## France DPO v3 (current)

| Preference | Train | Validation |
|---|---:|---:|
| factual_accuracy | 60 | 5 |
| contextual_humor | 122 | 8 |
| avoid_forced_humor | 61 | 4 |
| Total | 243 | 17 |

- Factual pairs compare a correct factual answer with a deliberately incorrect answer without a humor advantage.
- Contextual humor pairs compare source-grounded wit with a neutral answer; curated neutral paraphrases are used wherever available.
- Forced-humor pairs use 65 distinct deliberately weak suffixes.
- The SFT v4 and DPO v3 training facts are disjoint from both stages' validation facts; 260 normalized DPO prompts are unique.
- 119/130 neutral comparisons use a curated paraphrase; 87/130 fall within the chosen/rejected word-count ratio 0.8–1.25 (not token counts).
- Human semantic review and actual generation evaluation are pending. A preference label does not certify humor quality.
- Preserve DPO v2 as a Git baseline. See [structural audit](../_reports/FR_sft_v4_dpo_v3.json).

The DPO v3 coverage correction replaces 36 training pairs while retaining all 17 validation pairs and the preference counts. Every one of the eight country sections now has 30 or 31 training pairs, satisfying the existing generator coverage rule. The SFT v4 dataset is unchanged.
