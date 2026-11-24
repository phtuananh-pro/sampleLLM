# Geography generation — maintainer-only

This folder regenerates and audits the **already-committed English Wikipedia country-article knowledge base**. It is **not** part of the reader's install/prepare/train workflow.

## Inputs already committed

- `geography/source/countries.jsonl` — 194 curated country records, including Wikidata Q-IDs and ISO alpha-2 codes
- `geography/source/provenance.json` — country-index provenance
- `geography/knowledge/articles/*.md` and `geography/knowledge/manifest.json` — current frozen Wikipedia snapshot

**No script here generates or replaces the country index.** The former Wikidata source extractor was intentionally removed. Country index changes require separate manual review.

## Optional: refresh Wikipedia articles

From repo root, in your Python environment:

```powershell
python -m pip install -r geography_generation/requirements.txt
python geography_generation/validate_geography_source.py
python geography_generation/fetch_wikipedia_knowledge.py --limit 2  # preview, normally not needed
python geography_generation/fetch_wikipedia_knowledge.py              # resume/fetch missing articles
python geography_generation/validate_wikipedia_knowledge.py
```

The downloader resolves the existing country Q-IDs to English Wikipedia sitelinks, fetches a specific revision for each country, extracts readable Markdown and records a revision permalink, SHA-256 and retrieval metadata. It does not follow related links and does not create the country list. It resumes from a valid cache; use `--force` **only** to intentionally refresh committed articles.

To refresh while preserving the current source index, run:

```powershell
python geography_generation/fetch_wikipedia_knowledge.py --force
python geography_generation/validate_wikipedia_knowledge.py
git diff --stat geography/knowledge
```

Inspect changed pages, attribution and article facts; **then** commit the snapshot intentionally:

```powershell
git add geography/knowledge
git commit -m "data: update pinned Wikipedia article snapshot"
git push
```

## Licensing and review

Wikipedia prose is an adapted [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/) work, independently of Apache-2.0 source code. Preserve each original revision permalink and its contributor history in the manifest. Verify factual edge cases and controversial or stale statements; a successful SHA-256 validation is not a factual accuracy check.

Readers need only `python scripts/prepare_data.py --profile test`, which verifies the committed snapshot and downloads no Wikipedia pages.