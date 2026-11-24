# sampleLLM — Funny Geography Chatbot

A **small, from-scratch decoder-only language model** illustrating the lifecycle
**Base pretraining → supervised fine-tuning (SFT) → direct preference optimization (DPO)**.
The objective is to *observe model behavior changing through three independently
loadable checkpoints*, not to claim production-quality geographic accuracy.

The experiment is related to [Frontier Models Guide — Part V](https://frontiermodels.guide).
There is **no RAG, runtime retrieval, Wikipedia lookup at inference, or pretrained model**.

## Architecture

\`\`\`text
ONE-TIME MAINTAINER WORK                       CLONING READER
------------------------                       --------------
194-country index (CC0)
        |
        +--> Wikipedia article snapshot ------- committed geography/knowledge/
                       (CC BY-SA 4.0)                       |
                                                             +-----------------+
                                                     scripts/prepare_data.py   |
                                                             |                 |
                        FineWeb-Edu (pinned) -----------------+                 |
                                                             |                 |
                              Base  <--- Wiki article paragraphs + FineWeb ----+
                              SFT   <--- grounded Q&A from facts and articles
                              DPO   <--- preferred correct + playful vs plain
                              Eval  <--- held-out phrasing of factual questions
                                                             |
                            tokenizer + random tiny Llama -> 01_base
                                           01_base + SFT    -> 02_sft
                                           02_sft + DPO    -> 03_dpo
                                                             |
                                                Direct checkpoint inference
\`\`\`

**Important:** The committed article snapshot is the knowledge base. Generated
\`data/\` is *derived training data* and is deliberately Git-ignored. No reader
should fetch Wikipedia or run Wikidata queries to prepare data.

## For readers — prepare everything with ONE command

Prerequisites: Python 3.11+, suitable PyTorch/CUDA and the dependencies
in \`requirements.txt\`. Use a dedicated virtual environment for this repo.

PowerShell:

\`\`\`powershell
py -3.12 -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt

# First, a small data/pipeline pilot:
python scripts/prepare_data.py --profile test

# Then the full preparation when you are ready:
python scripts/prepare_data.py --profile full
\`\`\`

Bash:

\`\`\`bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python scripts/prepare_data.py --profile test
python scripts/prepare_data.py --profile full
\`\`\`

The command:

1. Verifies every article, its SHA-256 and source revision against
   \`geography/knowledge/manifest.json\` and the country index.
2. Builds **Base** paragraph-level train/validation data from Wikipedia.
3. Builds **SFT** factual questions plus Wikipedia-extracted country overviews.
4. Builds **DPO** preference pairs holding the factual answer fixed while adding
   a light, deterministic joke to the preferred answer.
5. Builds **held-out evaluation prompts** with distinct phrasings.
6. Downloads/reuses a **pinned FineWeb-Edu subset**, mixes it with the Wikipedia
   paragraphs **without duplicating Wikipedia paragraphs**, and validates all
   generated stages.

No training occurs during this command. FineWeb-Edu is downloaded only when
the local cache is missing or \`--force\` is requested. \`test\` targets
8,000 FineWeb training tokens and 1,000 validation tokens. \`full\` currently
targets 95 million and 1 million respectively; that download and subsequent
training can be substantial.

Outputs (all Git-ignored):

\`\`\`text
data/
  base/
    wikipedia_train.jsonl
    wikipedia_validation.jsonl
    wikipedia_manifest.json
    public/fineweb_train.jsonl
    public/fineweb_validation.jsonl
    public/source_manifest.json
    train.txt
    validation.txt
    dataset_manifest.json
  sft/train.jsonl, validation.jsonl, dataset_manifest.json
  dpo/train.jsonl, validation.jsonl, dataset_manifest.json
  eval/geography_eval.jsonl, dataset_manifest.json
\`\`\`

\`data/base/dataset_manifest.json\` records the **realized Wikipedia share**.
\`--geography-share 0.10\` is only an *advisory goal*; unlike the old synthetic
generator, the mixer does **not** repeat country paragraphs to force that
percentage. Larger FineWeb datasets can therefore dilute geographic facts.
Inspect the actual share before expensive training.

## For the maintainer — create the committed knowledge snapshot ONCE

**This source-building step is separate from the reader workflow.** The
scripts, not the articles, can be committed before the first download.

\`\`\`powershell
python -m pip install beautifulsoup4
python scripts/fetch_wikipedia_knowledge.py --limit 2   # optional test
python scripts/fetch_wikipedia_knowledge.py             # resumes, completes all 194
\`\`\`

The downloader:

- Reads the existing **194-country index** (\`geography/source/countries.jsonl\`).
- Resolves each country's correct English Wikipedia title from its Wikidata
  sitelink; this avoids ambiguous manual titles.
- Downloads the **article at a specific revision ID** via the Wikipedia API.
- Converts article text (headings, prose, lists, readable infobox fields) to
  Markdown in \`geography/knowledge/articles/AD.md\`, \`AU.md\`, etc.
- Writes \`geography/knowledge/manifest.json\` containing the permalink,
  revision ID/time, timestamp, country ID and exact article-file SHA-256.
- Resumes after interruptions and respects API backoff. A descriptive
  User-Agent with a working contact is required by Wikimedia; use
  \`--user-agent "sampleLLM/1.0 (contact@example.org)"\` as appropriate.

Before committing, inspect sample articles, confirm **194/194 entries** and
\`complete: true\`, then run:

\`\`\`powershell
python scripts/validate_wikipedia_knowledge.py
git add geography/knowledge
git commit -m "data: freeze English Wikipedia country-article snapshot"
git push
\`\`\`

**A snapshot does not automatically become part of Git.** Review it first.
Downloaded article text is copyrighted under **CC BY-SA 4.0**, not the
repository's Apache-2.0 source-code license. See
[knowledge attribution and license](geography/knowledge/README.md). Articles
were transformed to Markdown; the permanent revision URLs let readers
review the source and contributor history. Images are not included.

Do not rerun the downloader just to prepare models. Revisions are meant to be
stable between experiments; refreshing them is an explicit maintainer update
and requires regenerating derived datasets. The original country dataset and
Wikidata extraction utilities remain solely as a structured factual index.

## Train: one model, three checkpoints

First inspect \`data/\` and complete the tiny CPU smoke check:

\`\`\`powershell
python scripts/validate_datasets.py all
.\scripts\run_smoke_pipeline.ps1
\`\`\`

On Linux/macOS: \`bash scripts/run_smoke_pipeline.sh\`.

For a **quick Base GPU mechanics check** on a separate checkpoint:

\`\`\`powershell
python -m src.train_tokenizer --input data/base/train.txt --output data/base/tokenizer_pilot --vocab-size 4096 --model-max-length 1024
python -m src.pretrain --config configs/tiny_llama.json --tokenizer data/base/tokenizer_pilot --train-data data/base/train.txt --validation-data data/base/validation.txt --output checkpoints/base_pilot --max-steps 10 --batch-size 2 --device auto --log-steps 1 --disable-tqdm
\`\`\`

After verifying quality and sizing, train the normal three-stage lineage:

\`\`\`powershell
python scripts/run_pipeline.py --stages all --profile full
\`\`\`

The orchestrator revalidates its datasets, creates one tokenizer from the mixed
Base corpus, and saves separately loadable \`checkpoints/01_base\`,
\`02_sft\` and \`03_dpo\`. **Existing checkpoints are never silently overwritten.**

Or train Base directly after building your final tokenizer:

\`\`\`powershell
python -m src.train_tokenizer --input data/base/train.txt --output tokenizer --vocab-size 4096 --model-max-length 1024
python -m src.pretrain --config configs/tiny_llama.json --tokenizer tokenizer --train-data data/base/train.txt --validation-data data/base/validation.txt --output checkpoints/01_base --device auto
\`\`\`

Each trainer prints timestamp, current optimizer step/total steps, loss,
learning rate, elapsed time and approximate ETA. The final checkpoint
summaries include parameter counts, model architecture, device, metrics,
disk size and total time. \`--log-steps 1\` prints each update.

### Compare checkpoints

\`\`\`powershell
python -m src.infer --checkpoint checkpoints/01_base --mode completion --prompt "Denmark is"
python -m src.infer --checkpoint checkpoints/02_sft --prompt "What is the capital of Denmark?"
python -m src.infer --checkpoint checkpoints/03_dpo --prompt "What is the capital of Denmark?"
python -m src.compare_stages --eval-data data/eval/geography_eval.jsonl --max-prompts 10
\`\`\`

## What the experiment demonstrates (and does NOT demonstrate)

| Stage | What changes | Evidence |
|---|---|---|
| Base | Random weights learn to continue real Wikipedia/FineWeb text | Next-token training loss, checkpoint |
| SFT | A checkpoint learns to answer grounded questions | Held-out prompts, answers |
| DPO | A frozen SFT reference and trainable policy learn chosen/rejected preferences | Preference margins and side-by-side outputs |

**Limitations:** A tiny model trained from scratch may not recall even common
facts. The article corpus is much richer than the generated SFT/DPO questions;
the first SFT/DPO generator is intentionally simple and mainly covers capitals,
continents and extractive country summaries. The jokes are deterministic
**placeholders to demonstrate DPO mechanics**, not a validated funny dataset.
Review generated Q&A and preferences before serious training, and extend them
with grounded, human-reviewed examples if quality matters. Same-country
held-out text tests new wording, not truly unseen knowledge.

Wikipedia article text and its derived datasets may carry share-alike
obligations; do not label them Apache-2.0. The code itself is
[Apache-2.0](LICENSE); Wikidata structured facts are CC0.

## Repository layout

- \`geography/source/\`: stable structured country index (194 entries)
- \`geography/knowledge/\`: committed English Wikipedia article snapshots
- \`scripts/fetch_wikipedia_knowledge.py\`: **maintainer-only** acquisition
- \`scripts/validate_wikipedia_knowledge.py\`: source completeness and hashes
- \`scripts/prepare_data.py\`: **one-command reader preparation**
- \`scripts/build_wikipedia_datasets.py\`: Base, SFT, DPO and evaluation examples
- \`scripts/prepare_base_public.py\`: pinned FineWeb-Edu collector
- \`scripts/build_base_dataset.py\`: non-repeating mixed next-token corpus
- \`src/train_tokenizer.py\`, \`src/pretrain.py\`: tokenizer and Base
- \`src/posttrain_sft.py\`, \`src/posttrain_dpo.py\`: post-training
- \`src/infer.py\`, \`src/compare_stages.py\`: inference and comparison
- \`tests/\`: reproducibility, structure, source and checkpoint mechanics
