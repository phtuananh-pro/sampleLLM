# Humor source library (committed; not yet DPO preference pairs)

**Starting point:** 1,440 English joke examples copied verbatim from
[sampleJokesGPT](https://github.com/phtuananh-pro/sampleJokesGPT/tree/main/data)
with the original topic taxonomy. The source repository identifies
[Humor ShareGPT 5K](https://huggingface.co/datasets/briancconnelly/humor-sharegpt-5k)
as its upstream MIT-licensed source. Attribution and upstream Git blob identities
are in `sources.json`.

These records have `prompt`, `joke`, `style`, and `topics` keys; **they are
not DPO pairs**. The 1,440 jokes contain only 8 labeled `geography_countries`,
28 `travel_transport`, and 21 `history_culture` topics. Not all are useful
or suitable for a geographical assistant.

## Data curation contract

Use these jokes to study language patterns (puns, one-liners, dad jokes and
wordplay) and to inspire **new, geography-specific candidate replies**.
Before putting any pair into a training split, require:

1. A clearly phrased **geography question** or explicit request for a joke.
2. A **chosen** answer that remains factual when it states facts, and is
   actually relevant, coherent and funny.
3. A **rejected** answer that is less helpful/funny but not accidentally
   factually superior. Avoid reusing the same generic filler.
4. Source-country ISO code, Wikipedia revision/evidence references as relevant,
   original joke origin if adapted, and explicit human review status.
5. Topic-level, joke-origin-level and near-duplicate leakage checks before
   train/validation/test splitting.

For neutral factual questions, favor **correct, concise, lightly playful**
responses over forced jokes. For explicit joke requests, richer humor is okay.
Do not turn an unrelated joke into a geography fact.

### Candidate external datasets (NOT bundled)

- [TzJ2006/JokeGPT-Dataset](https://huggingface.co/datasets/TzJ2006/JokeGPT-Dataset)
  — MIT-labeled; has humor and offense *ratings* that could help rank
  candidates, subject to review of their provenance, scales, reliability and
  unsafe examples.
- [gnumanth/dad-jokes](https://huggingface.co/datasets/gnumanth/dad-jokes)
  — MIT-labeled, only 62 jokes; small supplementary wordplay source.
- [briancconnelly/humor-sharegpt-5k](https://huggingface.co/datasets/briancconnelly/humor-sharegpt-5k)
  — the upstream source of our existing set; don't import again without
  deduplicating.
- [2stacks/comedy-style-instruct](https://huggingface.co/datasets/2stacks/comedy-style-instruct)
  — labeled CC BY-NC 4.0. **Exclude** from our default redistributable corpus.

**Do not blindly mix raw jokes into the DPO trainer.** The final dataset
must contain structured `prompt/chosen/rejected` preference records.
See `geography/dataset/dpo/` for source curation, not generated runtime
`data/dpo/`. This folder alone does not change the training mixture.
