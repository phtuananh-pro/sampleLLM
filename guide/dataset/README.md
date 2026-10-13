# Frontier Models Guide training datasets

This bundle packages the guide-derived datasets for the complete `sampleLLM`
training lifecycle.

Guide version:

```text
7.6.3
```

Canonical source:

```text
guide/fullguide.md
```

## Directory structure

```text
data/
  base/
      guide_train_base.jsonl
      guide_validation_base.jsonl
      manifest.json
  sft/
      guide_train_sft.jsonl
      guide_validation_sft.jsonl
      manifest.json
  dpo/
      guide_train_dpo.jsonl
      guide_validation_dpo.jsonl
      manifest.json
  eval/
      guide_eval.jsonl
      manifest.json
dataset_audit.json
README.md
```

## Base dataset

Counts:

```text
train:      81
validation: 9
total:      90
```

The Base guide corpus uses chapter/meta-level logical documents rather than
whole Parts. Each record contains:

```text
id
source
text
title
token_count
```

The guide content itself is unchanged.

The 90 logical documents are split deterministically: every 10th document is
reserved for guide validation.

Important: these JSONL records do not contain literal `<|eos|>` markers.
When the final causal stream is assembled, the Base corpus builder should append
exactly one EOS token after every logical document:

```text
document
<|eos|>
next document
<|eos|>
```

Do not insert EOS at arbitrary 1024-token packing boundaries.

The guide Base validation file is a guide-specific validation slice. If the
repository's main Base perplexity evaluation intentionally remains FineWeb-only,
keep that policy; do not silently replace it with this guide validation set.

## SFT dataset

Counts:

```text
train:      1673
validation: 120
```

The records use the exact requested schema:

```json
{"chosen": [{"content": "...", "role": "assistant"}], "id": "...", "preference_reason": "...", "prompt": [{"content": "...", "role": "user"}], "provenance": {"generation": "curated-grounded", "source_file": "guide/fullguide.md"}, "rejected": [{"content": "...", "role": "assistant"}], "source": "frontier-models-guide"}
```

Codex should copy these rows unchanged when constructing the final SFT mixture.

## DPO dataset

Counts:

```text
train:      1673
validation: 120
```

The records use the exact requested schema:

```json
{"completion": [{"content": "...", "role": "assistant"}], "id": "...", "prompt": [{"content": "...", "role": "user"}], "provenance": {"generation": "curated-grounded", "source_file": "guide/fullguide.md"}, "source": "frontier-models-guide"}
```

Codex should copy these rows unchanged when constructing the final DPO mixture.

## Evaluation dataset

`data/eval/guide_eval.jsonl` contains 120 held-out guide evaluation
items.

Every row has:

```text
id
prompt
reference_answer
required_points
source
training_use=false
```

These rows must never be included in SFT or DPO training.

## Manifests

Each stage manifest follows the requested core format:

```json
{
  "documents": 12,
  "generator_version": "v1",
  "guide_version": "7.6.3"
}
```

and adds stage-specific fields such as train/validation counts, source file,
schema, or split policy.

## Audit

`dataset_audit.json` records:

- row counts;
- Base token statistics;
- schema checks;
- evaluation/training exact-prompt overlap checks;
- SHA-256 hashes for every generated JSONL file.

Codex should run the repository's normal dataset validators after copying these
files and before starting any training.
