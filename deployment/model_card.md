---
license: apache-2.0
base_model: Qwen/Qwen3.5-2B-Base
base_model_relation: adapter
library_name: peft
pipeline_tag: text-generation
language:
- en
tags:
- geography
- humor
- lora
- dpo
---

# FunnyGeography — cumulative DPO adapter

Try the [chatbot](https://huggingface.co/spaces/phtuananh-pro/FunnyGeography).
Training code, datasets and evaluation methodology: [sampleLLM](https://github.com/phtuananh-pro/sampleLLM), a practical companion to [Frontier Models guide](https://frontiermodels.guide/).

This is a LoRA adapter, not a standalone or merged model. Load it with
Qwen/Qwen3.5-2B-Base at revision `BASE_REVISION_PLACEHOLDER` and use the bundled
tokenizer and chat template. The release.json receipt records artifact hashes.
The cumulative CPT → SFT → DPO training covers 194 country entries, with rank 16
and alpha 32. The chatbot uses independent English questions, no system prompt,
greedy decoding and up to 100 generated tokens. See the source repository's
inference and deployment documentation.

## Limitations

Educational demonstration, not an authoritative or current geography reference.
It may hallucinate facts, repeat text or produce inappropriate humor. Training
validation metrics are not factual accuracy; an independent final checkpoint
comparison was skipped in the recorded training run.

## License and attribution

Copyright (c) 2026 Tuan Anh for original adapter contributions, Apache-2.0 to
the extent of the author's rights. The base and bundled tokenizer retain their
upstream Apache-2.0 license. Wikipedia source material and copyrightable
adaptations retain CC BY-SA 4.0; Wikidata structured data is CC0. The applicability
of ShareAlike to trained weights is unsettled. No grant overrides third-party
rights. See [source attribution and notices](https://github.com/phtuananh-pro/sampleLLM/blob/main/THIRD_PARTY_LICENSES.md)
and [Wikipedia source manifest](https://github.com/phtuananh-pro/sampleLLM/blob/main/geography/knowledge/manifest.json).
