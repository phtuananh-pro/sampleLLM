---
base_model: Qwen/Qwen3.5-2B-Base
library_name: peft
pipeline_tag: text-generation
license: apache-2.0
tags:
- dpo
- lora
- geography
---

# France geography chatbot — DPO adapter

A cumulative LoRA adapter trained through CPT, SFT and DPO on France geography data using Qwen3.5-2B-Base. It is intended for educational demonstrations of domain adaptation and preference learning.

For installation, downloading the matching base, and direct inference, see the [repository README](../../README.md#3-inference--no-training-required). No intermediate adapter or training dataset is required. The original base revision SHA is not recorded in this bundle.

The model can produce inaccurate or unhelpful responses. It is not a reliable geography reference.

See [LICENSE](LICENSE), [NOTICE](NOTICE) and [third-party licenses](../../THIRD_PARTY_LICENSES.md) for model and dataset terms.
