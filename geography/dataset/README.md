# Geography training datasets

The datasets cover 194 countries in the committed [country index](../source/README.md). They are derived from the English Wikipedia knowledge snapshot and designed to illustrate the distinct data formats and objectives of CPT, SFT and DPO.

## From knowledge to training data

```text
Wikidata country index (ISO codes, country identities)
        |
English Wikipedia articles -> cleaned Markdown knowledge files
        |
        +--> CPT: source passages
        +--> SFT: questions and desired answers
        +--> DPO: questions with chosen/rejected answers
        +--> Evaluation: separate questions and reference answers
        |
Local preparation -> trainer-ready files in data/
```

The raw knowledge is stored as one Markdown article per country in [../knowledge/articles/](../knowledge/articles/). The [knowledge manifest](../knowledge/manifest.json) records the original Wikipedia revision, attribution and file hash.

## Dataset structure

| Path | Contents |
|---|---|
| `cpt/` | Country-specific source passages for continued pretraining |
| `sft/` | Country-specific supervised question-answer examples |
| `dpo/geography/` | Country-specific preference pairs |
| `eval/` | Questions and reference answers for evaluation |
| [Complete-country bundles](world_v1/manifest.json) | Compact, source-grounded records for the complete country selection, expanded locally by the preparation script |

The individual JSONL files support France, Vietnam and the United States; the complete-country bundles supply the additional countries. For the full-country selection France uses the same curated files, while the other countries are loaded from the compact bundles.

## Training objectives

- **CPT:** extracts factual passages from the Markdown articles. The trainer learns next-token prediction on the resulting text.
- **SFT:** a user question and a desired assistant answer, factual with relevant humor when appropriate. The loss supervises the assistant completion.
- **DPO:** a user question with a chosen and rejected answer. The preference favors factual accuracy, contextual humor over dry responses, and relevant humor over forced jokes.
- **Evaluation:** separate questions and expected answers to inspect trained model behavior.

Example SFT record (simplified):

```json
{"prompt":[{"role":"user","content":"What is the capital of France?"}],"completion":[{"role":"assistant","content":"Paris."}]}
```

Example DPO record (simplified):

```json
{"prompt":[{"role":"user","content":"What is the capital of France?"}],"chosen":[{"role":"assistant","content":"Paris."}],"rejected":[{"role":"assistant","content":"Lyon."}]}
```

## Prepare data for training

From the repository root, after downloading the pretrained model:

```bash
python scripts/prepare_data.py --profile full --countries FR
```

Replace `FR` with another ISO country code, or use `--countries all` for all 194 countries. No Wikipedia download or external API is required. Preparation checks the committed source data and creates:

| Generated path | Contents |
|---|---|
| `data/cpt/train.txt`, `validation.txt` | Text for causal language modeling |
| `data/sft/train.jsonl`, `validation.jsonl` | Prompt/completion records |
| `data/dpo/train.jsonl`, `validation.jsonl` | Prompt/chosen/rejected records |
| `data/eval/geography_eval.jsonl` | Evaluation questions |

The generated files are ignored by Git. Keep the committed data and provenance manifests intact.

## Coverage and limitations

| Stage | France train / validation | All countries train / validation |
|---|---:|---:|
| CPT source passages | 167 / 16 | 21,682 / 2,369 |
| SFT | 1,240 / 85 | 24,926 / 2,018 |
| DPO | 243 / 17 | 17,220 / 1,363 |
| Evaluation prompts | 16 | 1,209 |

Training and validation splits are checked for leakage within the supervised data. Held-out questions do not guarantee unseen facts, since CPT or the pretrained base may contain related facts. The datasets are AI-curated or automatically generated and not fully human-reviewed. Factual and humor quality should be assessed independently.

Wikipedia text and copyrightable adaptations are CC BY-SA 4.0; Wikidata structured data is CC0. See [third-party licenses](../../THIRD_PARTY_LICENSES.md).
