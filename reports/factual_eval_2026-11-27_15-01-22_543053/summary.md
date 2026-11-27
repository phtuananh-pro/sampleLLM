# Controlled factual evaluation (post-DPO)

Teacher-forced reference likelihood uses the factual answer when available and measures conditional prediction, not factual knowledge. EOT probability after the bare fact is not a desired stopping target for humorous answers; natural EOT measures actual termination. Lexical overlap is not factual accuracy. Base chat performance also depends on instruction-following ability. Fact holdout is relative to SFT only, not CPT or original pretraining.

- Questions: 85; fact groups: 17
- SFT validation SHA-256: 27d6c5965b9554e954ccd3895eddaadcb871a01d15f16f1df62b23957e054287

| Stage | Reference NLL | Token top-1 | EOT probability | Natural EOT | Lexical F1 |
|---|---:|---:|---:|---:|---:|
| pretrained | 1.95993 | 60.34% | 33.23% | 62.35% | 0.275 |
| cpt | 1.93645 | 60.43% | 32.71% | 58.82% | 0.271 |
| sft | 1.29999 | 67.84% | 14.53% | 100.00% | 0.354 |
| dpo | 1.42000 | 66.72% | 3.10% | 100.00% | 0.347 |

## DPO versus SFT

Human review: humor preference -1=SFT, 0=tie, 1=DPO; assess factual accuracy separately. Lower exact-reference likelihood may reflect style changes, not factual regression.
- reference_mean_nll delta (DPO minus SFT): +0.12001
- reference_top1_accuracy delta (DPO minus SFT): -0.01121
- natural_eot_rate delta (DPO minus SFT): +0.00000
- mean_eot_probability delta (DPO minus SFT): -0.11438
- mean_lexical_f1 delta (DPO minus SFT): -0.00678

## Per-fact comparisons

| Fact ID | Variants | Seen in SFT training | pretrained NLL | cpt NLL | sft NLL | dpo NLL |
|---|---:|---|---:|---:|---:|---:|
| FR:FR:culture:annual-cycling-race-tour-de-france | 5 | False | 1.2153 | 1.2082 | 0.7949 | 1.0134 |
| FR:FR:culture:awards-michelin-stars | 5 | False | 4.1610 | 4.1239 | 2.3246 | 2.3087 |
| FR:FR:culture:baron-pierre-de-coubertin | 5 | False | 1.2199 | 1.2035 | 0.8727 | 0.9557 |
| FR:FR:culture:the-french-open-also-called-roland-garros | 5 | False | 1.4892 | 1.4745 | 1.4339 | 1.6373 |
| FR:FR:demographics:in-1802-napoleon-created-the-lyc-e | 5 | False | 1.2218 | 1.1827 | 0.6838 | 0.7321 |
| FR:FR:economy:except-andorra | 5 | False | 2.1028 | 2.0695 | 1.1021 | 1.1558 |
| FR:FR:etymology:trap-bath-split | 5 | False | 3.0758 | 3.0560 | 2.5779 | 2.6719 |
| FR:FR:general:french-guiana-in-south-america | 5 | False | 1.3091 | 1.2705 | 0.4449 | 0.3543 |
| FR:FR:general:maritime-border-with-the-united-kingdom | 5 | False | 2.0207 | 2.0175 | 1.1084 | 1.2788 |
| FR:FR:geography:empties-into-the-atlantic-ocean | 5 | False | 0.6420 | 0.6318 | 0.4108 | 0.4753 |
| FR:FR:geography:more-than-140-species-of-trees | 5 | False | 1.9791 | 1.9639 | 1.2806 | 1.4163 |
| FR:FR:history:established-the-merovingian-dynasty | 5 | False | 1.5261 | 1.5138 | 0.8060 | 1.0722 |
| FR:FR:history:metric-system | 5 | False | 2.8707 | 2.8392 | 1.6875 | 1.7520 |
| FR:FR:history:renamed-brittany | 5 | False | 2.7367 | 2.6776 | 2.4874 | 2.7349 |
| FR:FR:history:standardisation-of-french | 5 | False | 2.8682 | 2.8308 | 1.7095 | 1.9328 |
| FR:FR:politics:13-regions-in-metropolitan-france | 5 | False | 1.7916 | 1.7425 | 1.0341 | 1.2158 |
| FR:FR:politics:uninhabited-island | 5 | False | 1.9203 | 1.9339 | 1.2545 | 1.2633 |

Review human_review.csv: 0=incorrect, 1=partial, 2=correct; blank=unreviewed.
Do not treat lexical F1 or likelihood as human factual grades.
