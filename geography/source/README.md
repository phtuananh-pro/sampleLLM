# Canonical geography source — extraction, curation and validation

**Goal:** maintain one independently reviewable source of geographic facts for the Funny Geography Chatbot. The current `countries.jsonl` has 194 entries (193 UN members and Taiwan); use this guide to rebuild or audit the source. Base prose is generated separately.

## 1. Scope and source of truth

- **Primary source:** Wikidata structured country/capital/continent properties, licensed CC0. See [Wikidata Query Service](https://query.wikidata.org/) and [Wikidata licensing](https://www.wikidata.org/wiki/Wikidata:Licensing).
- **Selected scope:** **193 current United Nations members plus Taiwan (194 records)**, with ISO 3166-1 alpha-2 codes. Treat this as a curated membership set, not an automatic output of a SPARQL query.
- **Fields:** Wikidata country ID (Q-ID), ISO alpha-2 code, English country label, capital place ID(s)/label(s), and continent label(s).
- **Never merge contradictory values silently.** Multiple capitals, no official capital, cross-continental countries, spelling changes, disputed entities, and incomplete Wikidata statements need a documented selection or exception policy.
- Use a **single reviewed snapshot**. Preserve retrieval time, extraction query, SHA-256 of the committed JSONL, and source revision/dump identifier if available. A timestamped live SPARQL query is reproducible only as *our saved snapshot*, not as a time-travel query.
- **Do not generate random Q&A or prose in this stage.** Facts first, training examples later.

## 2. Extract candidate records from Wikidata

**Recommended — create an audit-friendly draft automatically (no ML dependencies):**

```powershell
python scripts/fetch_geography_source.py
```

This saves `geography/source/countries.candidate.jsonl` and
`geography/source/provenance.candidate.json`, plus a summary of missing
capitals, missing continents and duplicate ISO codes. They are intentionally
**uncommitted candidates**, not approved canonical facts.

If the query endpoint is unavailable, download the exact query as SPARQL
JSON in your browser and run:

```powershell
python scripts/fetch_geography_source.py --input-json path/to/wikidata-results.json
```

Review the candidate records, resolve the exceptions below, and verify that
the curated membership set contains the intended 193 UN members plus Taiwan.
Rename the reviewed candidate file to `countries.jsonl`, then create/update
`provenance.json` with the canonical file's new SHA-256 and actual review
details. **A draft should never be silently promoted to canonical.**

**Manual alternative:** Open https://query.wikidata.org/ and run this **starting-point query** (review the returned rows; it is intentionally not a turnkey 193-state export):

```sparql
SELECT ?country ?countryLabel ?iso ?capital ?capitalLabel ?continent ?continentLabel
WHERE {
  ?country wdt:P463 wd:Q1065.  # member of United Nations
  ?country wdt:P297 ?iso.      # ISO 3166-1 alpha-2
  OPTIONAL { ?country wdt:P36 ?capital. }   # capital
  OPTIONAL { ?country wdt:P30 ?continent. } # continent
  SERVICE wikibase:label { bd:serviceParam wikibase:language "en". }
}
ORDER BY ?iso
```

The query may include historical, duplicated, multi-valued, or incomplete claims. **Review results against the chosen membership scope** and document any explicit exceptions. Wikidata P463 values may have qualifiers and historic memberships; the predicate above does not enforce current membership by itself. An authoritative UN membership list may be used to **verify membership**, but geographic fact values should remain traceable to the canonical Wikidata extraction; note the scope-verification source in provenance.

For the manual alternative, export the result to CSV/JSON for your own review. Normalize it into **one JSON object per country**, UTF-8, one line per row, sorted ascending by `iso_alpha2`, at:

```text
geography/source/countries.jsonl
```

**Example record (documentation only):**

```json
{"wikidata_id":"Q408","iso_alpha2":"AU","name":"Australia","capitals":[{"wikidata_id":"Q3114","name":"Canberra"}],"continents":["Oceania"]}
```

Schema:
- `wikidata_id`: required nonempty country Q-ID (`Q123`).
- `iso_alpha2`: required **unique** uppercase two-letter ISO code.
- `name`: required, English, nonempty.
- `capitals`: required list of `{"wikidata_id":"Q...","name":"..."}`; can include **multiple capitals**. If empty, supply a nonempty `capital_note` explaining why (e.g. no official capital).
- `continents`: required nonempty list of English labels; multiple permitted for transcontinental cases.
- `capital_note`: optional nonempty human-readable explanatory text; avoid fake single-capital claims.
- Do not add alternate fact sources or learned answer text to this canonical file.

## 3. Validate first; record SHA-256

The validator requires **no external Python dependencies**.

```powershell
python scripts/validate_geography_source.py --skip-provenance --print-sha256
```

It rejects malformed JSON, invalid Q-IDs/codes, missing fields, duplicate countries/codes, duplicate capitals/continents, empty unexplained capital lists, and unsorted rows. It prints the actual count and SHA-256 of the raw committed bytes.

Create `geography/source/provenance.json`:

```json
{
  "dataset": "Wikidata",
  "license": "CC0-1.0",
  "retrieved_at_utc": "2026-11-22T15:00:00Z",
  "source_revision": "record actual dump revision or live-query snapshot description",
  "query": "paste full SPARQL query or URL of the saved query",
  "scope": "193 current UN members plus Taiwan, matched to ISO 3166-1 alpha-2",
  "scope_verification": "record the UN-membership verification source and date",
  "content_sha256": "paste the lowercase SHA-256 printed by validator",
  "notes": "reviewed exceptions, historical-property filtering, cross-continent and capital policies"
}
```

Replace **all placeholders**, including the date, with actual observed details.

Then run:

```powershell
python scripts/validate_geography_source.py
```

Inspect the result. For the selected membership scope, the printed count should be **194** (193 UN member states plus Taiwan). This is a reviewer assertion rather than a hardcoded count in the structural validator.

## 4. Commit just the source

```powershell
git add geography/source/countries.jsonl geography/source/provenance.json
git commit -m "data: pin reviewed geography canonical source"
```

Do **not** commit raw query exports, generated pretraining/SFT/DPO data, checkpoints, or internal notes. Once the canonical source is frozen, the next task is to implement/generate geography prose, Q&A, preference pairs and held-out evaluation from it, then run training.

## Known problems to review before freezing

- **Several capitals:** South Africa has multiple seats of government; avoid collapsing all definitions without a policy.
- **No official capital:** Nauru has no designated official capital; record an explicit note instead of inventing one.
- **Transcontinental classification:** decide and record a consistent convention for geographic continent labels.
- **Repeated relations:** a SPARQL export may contain a Cartesian product of multi-valued capitals/continents; deduplicate each array deterministically.
- **Current vs historical claims:** qualifiers and current political status need human review.
