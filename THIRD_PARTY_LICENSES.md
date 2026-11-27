# Third-party licenses and attribution

The root [MIT license](LICENSE) applies to original sampleLLM code and documentation, not to every file in the repository.

| Material | License |
|---|---|
| Original sampleLLM code and documentation | MIT |
| Qwen3.5 Base models and Qwen tokenizer assets | Apache-2.0 |
| Original trained LoRA adapter weights | Apache-2.0, to the extent of the project author's rights |
| Wikipedia text and copyrightable adaptations | CC BY-SA 4.0 |
| Wikidata structured data | CC0 1.0 |
| Imported humor source library | MIT, as identified by the source repositories |

## Models

- [Qwen3.5-2B-Base](https://huggingface.co/Qwen/Qwen3.5-2B-Base) — [upstream license](https://huggingface.co/Qwen/Qwen3.5-2B-Base/blob/main/LICENSE).
- [Qwen3.5-0.8B-Base](https://huggingface.co/Qwen/Qwen3.5-0.8B-Base) — [upstream license](https://huggingface.co/Qwen/Qwen3.5-0.8B-Base/blob/main/LICENSE).
- [France DPO adapter](trained_models/03_dpo_FR/): cumulative LoRA adaptation of Qwen3.5-2B-Base using CPT, SFT and DPO. Copyright (c) 2026 Tuan Anh for original contributions. See [Apache-2.0 license](trained_models/03_dpo_FR/LICENSE) and [NOTICE](trained_models/03_dpo_FR/NOTICE).

The frozen backbone is downloaded separately. Bundled tokenizer assets retain upstream terms and applicable copyright and attribution notices. The Apache-2.0 grant does not waive third-party rights. Whether training on CC BY-SA material makes model weights an adaptation subject to ShareAlike is unsettled; this repository makes no determination that such obligations are inapplicable.

## Geography data

English Wikipedia contributors: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). The [knowledge manifest](geography/knowledge/manifest.json) identifies source articles and revisions for attribution. The articles were converted to Markdown, and passages extracted and transformed into training and evaluation records. Copyrightable adaptations retain CC BY-SA 4.0. Preserve attribution, license links and modification notices when redistributing these materials, including generated datasets. See the [Wikimedia terms of use](https://foundation.wikimedia.org/wiki/Terms_of_Use).

Wikidata contributors: [CC0 1.0](https://creativecommons.org/publicdomain/zero/1.0/). Structured facts retain source identifiers.

## Humor source library

The [imported files](geography/dataset/dpo/humor/) originate from [sampleJokesGPT](https://github.com/phtuananh-pro/sampleJokesGPT) (copyright 2026 Tuan Anh Pham; MIT), which identifies [Humor ShareGPT 5K](https://huggingface.co/datasets/briancconnelly/humor-sharegpt-5k) as its upstream MIT-licensed source. See [provenance](geography/dataset/dpo/humor/sources.json). Preserve applicable MIT notices. The upstream dataset's full copyright notice and individual joke rights have not been independently verified.

## Other material

Python dependencies retain their respective licenses. The independently published [Frontier Models guide](https://frontiermodels.guide/) is governed by its own license, not this repository's MIT license.
