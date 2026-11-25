# Offline geography dataset generation

Maintainer-only stage: **create and review datasets before changing training**.

Source inputs are committed:
- `geography/source/countries.jsonl` (curated country/capital/continent facts; Wikidata CC0)
- `geography/knowledge/articles/<ISO>.md` (194 revision-pinned Wikipedia articles; adapted CC BY-SA 4.0)
- `geography/knowledge/manifest.json` (attribution, revision IDs, SHA-256)

Node.js 20+ (no npm dependencies):

```powershell
node dataset_generation/generate_all.mjs --countries IS,JP,VN --force
node dataset_generation/generate_all.mjs --force
node --test dataset_generation/test_generation.mjs
```

Output is committed under `geography/dataset/` by country:
- `cpt/<ISO>.jsonl`: as many distinct full source prose paragraphs as the article contains; section/paragraph metadata, no source text repetition
- `sft/<ISO>.jsonl`: correct capital and continent facts, selected infobox attributes, extractive section/subsection answers
- `dpo/geography/<ISO>.jsonl`: context-sensitive lightweight witty/emoji preference candidates, **not** independently humor-rated
- `eval/<ISO>.jsonl`: held-out *wordings*, but not held-out facts or countries
- `DATASET_REPORT.json`: counts, country and topic coverage, readiness flags

All rows include source provenance; automated questions and humor are explicitly marked as requiring review. This generator uses no LLM or API and never invents extra geographic facts. Some automatically generated questions are awkward or vague: count alone cannot establish usefulness.

**Quality gate before wiring pipeline:** inspect a diverse 10-country sample, correct misleading or dated facts, rewrite weak jokes, check prompt/answer alignment, near duplicates and train/eval leakage, then approve a frozen dataset version. The copied `dpo/humor/` raw joke source remains separate; it is not yet `chosen/rejected` data.

This generator intentionally **does not modify** `scripts/prepare_data.py` or model training code. It refuses to overwrite existing generated datasets unless `--force` is given. A rerun should be diff-reviewed before committing.

Wikipedia articles and their adapted excerpts must retain **CC BY-SA 4.0** and per-revision attribution; this requirement is separate from source code licensing.
