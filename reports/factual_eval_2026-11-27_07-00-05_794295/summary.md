# Controlled factual evaluation (post-DPO)

Teacher-forced reference likelihood measures conditional prediction, not factual knowledge. Lexical overlap is not factual accuracy. Base chat performance also depends on instruction-following ability. Fact holdout is relative to SFT only, not CPT or original pretraining.

- Questions: 85; fact groups: 17
- SFT validation SHA-256: 92d9895a80ecaf97e1d97664c81e006b6011e2b10932729c81cd6e544357aac0

| Stage | Reference NLL | Token top-1 | EOT probability | Natural EOT | Lexical F1 |
|---|---:|---:|---:|---:|---:|
| pretrained | 1.95993 | 60.34% | 33.23% | 62.35% | 0.275 |
| cpt | 1.93645 | 60.43% | 32.71% | 58.82% | 0.271 |
| sft | 1.33216 | 67.93% | 99.65% | 100.00% | 0.462 |
| dpo | 1.37030 | 68.02% | 99.70% | 100.00% | 0.456 |

## DPO versus SFT

Human review: humor preference -1=SFT, 0=tie, 1=DPO; assess factual accuracy separately. Lower exact-reference likelihood may reflect style changes, not factual regression.
- reference_mean_nll delta (DPO minus SFT): +0.03814
- reference_top1_accuracy delta (DPO minus SFT): +0.00086
- natural_eot_rate delta (DPO minus SFT): +0.00000
- mean_eot_probability delta (DPO minus SFT): +0.00050
- mean_lexical_f1 delta (DPO minus SFT): -0.00595

## Per-fact comparisons

| Fact ID | Variants | Seen in SFT training | pretrained NLL | cpt NLL | sft NLL | dpo NLL |
|---|---:|---|---:|---:|---:|---:|
| FR:FR:culture:annual-cycling-race-tour-de-france | 5 | False | 1.2153 | 1.2082 | 0.6877 | 0.8016 |
| FR:FR:culture:awards-michelin-stars | 5 | False | 4.1610 | 4.1239 | 2.2743 | 2.3367 |
| FR:FR:culture:baron-pierre-de-coubertin | 5 | False | 1.2199 | 1.2035 | 1.0746 | 1.0974 |
| FR:FR:culture:the-french-open-also-called-roland-garros | 5 | False | 1.4892 | 1.4745 | 1.4205 | 1.4789 |
| FR:FR:demographics:in-1802-napoleon-created-the-lyc-e | 5 | False | 1.2218 | 1.1827 | 0.6283 | 0.6472 |
| FR:FR:economy:except-andorra | 5 | False | 2.1028 | 2.0695 | 1.4322 | 1.4920 |
| FR:FR:etymology:trap-bath-split | 5 | False | 3.0758 | 3.0560 | 2.3463 | 2.3836 |
| FR:FR:general:french-guiana-in-south-america | 5 | False | 1.3091 | 1.2705 | 0.4040 | 0.3643 |
| FR:FR:general:maritime-border-with-the-united-kingdom | 5 | False | 2.0207 | 2.0175 | 1.1701 | 1.1564 |
| FR:FR:geography:empties-into-the-atlantic-ocean | 5 | False | 0.6420 | 0.6318 | 0.4340 | 0.4422 |
| FR:FR:geography:more-than-140-species-of-trees | 5 | False | 1.9791 | 1.9639 | 1.2550 | 1.3114 |
| FR:FR:history:established-the-merovingian-dynasty | 5 | False | 1.5261 | 1.5138 | 0.6771 | 0.6950 |
| FR:FR:history:metric-system | 5 | False | 2.8707 | 2.8392 | 1.8800 | 1.9456 |
| FR:FR:history:renamed-brittany | 5 | False | 2.7367 | 2.6776 | 2.7274 | 2.8266 |
| FR:FR:history:standardisation-of-french | 5 | False | 2.8682 | 2.8308 | 1.9223 | 2.0173 |
| FR:FR:politics:13-regions-in-metropolitan-france | 5 | False | 1.7916 | 1.7425 | 0.8130 | 0.8089 |
| FR:FR:politics:uninhabited-island | 5 | False | 1.9203 | 1.9339 | 1.1900 | 1.1687 |

Review human_review.csv: 0=incorrect, 1=partial, 2=correct; blank=unreviewed.
Do not treat lexical F1 or likelihood as human factual grades.
