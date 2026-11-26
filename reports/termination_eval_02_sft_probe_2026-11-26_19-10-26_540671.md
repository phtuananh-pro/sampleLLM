# SFT termination evaluation

- Checkpoint: `checkpoints/02_sft_probe`
- Validation data: `data/sft/train.jsonl`
- Examples: 1
- Generation settings: `{"max_new_tokens": 128, "do_sample": false, "repetition_penalty": 1.0, "no_repeat_ngram_size": 0, "num_beams": 1, "min_new_tokens": 0, "length_penalty": 1.0, "early_stopping": false, "use_cache": true, "pad_token_id": 248044, "termination_token_ids": [248044, 248046], "assistant_end_token": 248046}`

## Supervision diagnostics

- Supervised assistant `<|im_end|>` targets: 1/1 (100.00%)
- Masked assistant `<|im_end|>` targets: 0/1 (0.00%)
- Missing assistant `<|im_end|>` targets: 0/1 (0.00%)
- Truncated before `<|im_end|>`: 0/1 (0.00%)

## Teacher-forced next-token diagnostics

- Examples scored: 1
- Mean `<|im_end|>` probability: 0.9999890327453613
- Median `<|im_end|>` probability: 0.9999890327453613
- `<|im_end|>` top-1 accuracy: 100.0%

## Free generation

- Natural terminator rate: 100.00%
- Other tokenizer stop-token rate: 0.00%
- Empty-answer termination rate: 0.00%
- Potentially incomplete by reference token length (<50% of reference): 0.00%
- Continues after an exact normalized reference prefix: 0.00%
- Maximum-token exhaustion rate: 0.00%
- Generated tokens mean / median (including stop): 11 / 11
- Potentially incomplete and reference-prefix flags are length/text diagnostics only, not semantic correctness labels.

## Generation examples

### validation-1

- Prompt: [{'content': 'Which countries border France to the southeast?', 'role': 'user'}]
- Reference: Italy and Monaco border metropolitan France to the southeast.
- Generated: Italy and Monaco border metropolitan France to the southeast.
- Tokens: 11 total / 10 generated IDs / 10 decoded text; natural_EOT=True; other_stop=False; empty=False; potentially_incomplete_by_length=False; continuation_after_reference_prefix=False; exhausted=False

Termination measurements do not establish factual correctness. Length-based incompleteness and exact-reference-prefix continuation flags are inspection aids; they do not classify valid paraphrases or semantic correctness.
