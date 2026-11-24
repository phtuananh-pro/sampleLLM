# Geography knowledge base — committed Wikipedia snapshot

This directory includes **194 Markdown country articles** under `articles/<ISO>.md` and `manifest.json` with each article's original English Wikipedia title, permanent revision URL, revision timestamp, retrieval timestamp and SHA-256. `geography/source/countries.jsonl` is the fixed input identity list.

**Readers:** the knowledge is already in Git. Do **not** download Wikipedia or run any source-generation script. Run the root `scripts/prepare_data.py` to derive Base/CPT, SFT, DPO and evaluation splits.

**Copyright and attribution:** English Wikipedia contributors, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/); each `manifest.json` article permalink identifies its original revision and contributor history. We transformed the source HTML into cleaned Markdown, omitting navigation, some tables/footnotes and images. The adapted article text remains separately licensed from the repo's Apache-2.0 program code. The index is Wikidata CC0. 

**Maintainers:** see [../../geography_generation/README.md](../../geography_generation/README.md) for the optional one-time article-refresh workflow. Editing article bytes without updating `manifest.json` invalidates the snapshot.