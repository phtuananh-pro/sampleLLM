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
