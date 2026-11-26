# Qwen3-0.6B-Base + frozen LoRA: boundary-token failure

Historical investigation, November 2026. This is not a limitation demonstrated for all base models or all LoRA methods.

## Observation and diagnosis

France SFT learned answer content but failed to emit thinking and assistant-end tokens. Increasing EOT loss weight to 10 and overfitting 20 training examples for 400 optimizer steps did not fix it. The actual TRL batch matched reconstructed labels; conversation boundary targets were supervised. In the first memorization example, ordinary content-token probabilities were above 99.89% after Run 6, while boundary-token probabilities were about 0.042%.

The original BF16 tied embedding/output matrix contained **291 identical rows** for the conversation-specific tokens, including 29 valid tokenizer entries and 262 padding rows. A further near-equality scan found 2,228 rows within relative L2 distance 0.001 (including exact duplicates). Several recurring garbage token IDs had almost identical embeddings.

For a frozen bias-free output head, identical rows have identical logits for every possible hidden state. The exact duplicate group gives a rigorous maximum per-token softmax probability of 1/291 (0.3436%) over the full model vocabulary. Near duplicates explain further competition qualitatively, but do not establish a rigorous 1/2228 bound. Rank alone can hide ties. Selectively training the embeddings/output rows would remove the exact structural constraint, but that alternative was not tested.

Qwen3.5-2B-Base was chosen because its [model card](https://huggingface.co/Qwen/Qwen3.5-2B-Base) explicitly describes pretrained conversation-control tokens for LoRA adaptation and it offers more capacity than 0.6B. This is a hypothesis-driven migration; new model performance remains to be measured.

## Reproducible historical evidence

All artifacts remain in the [final Qwen3 branch snapshot](https://github.com/phtuananh-pro/sampleLLM/tree/c6af49981755e84991f157e8468605a03dac38e9):

- [Embedding audit](https://github.com/phtuananh-pro/sampleLLM/blob/c6af49981755e84991f157e8468605a03dac38e9/reports/debug_embeddings_2026-11-26_15-55-05_769040.json)
- [Token-level and actual trainer batch audit](https://github.com/phtuananh-pro/sampleLLM/blob/c6af49981755e84991f157e8468605a03dac38e9/reports/debug_sft_2026-11-26_15-17-13_225100.json)
- [Run 6 overfit evaluation](https://github.com/phtuananh-pro/sampleLLM/blob/c6af49981755e84991f157e8468605a03dac38e9/reports/termination_eval_02_sft_run6_overfit_2026-11-26_13-02-00_789964.md)
- [Checkpoint metadata](https://github.com/phtuananh-pro/sampleLLM/tree/c6af49981755e84991f157e8468605a03dac38e9/checkpoints_without_models)

Retrieve that snapshot separately if reproducing the experiment. Never load its adapters against Qwen3.5.
