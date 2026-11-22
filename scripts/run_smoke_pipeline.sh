#!/usr/bin/env bash
set -euo pipefail

# Mechanical validation only: tiny model, tiny geography-derived slices, one update
# per learned stage, one generated token, and one held-out comparison prompt.
PYTHON_BIN="${PYTHON_BIN:-python}"
SMOKE_ROOT="${SMOKE_ROOT:-checkpoints/smoke}"
TOKENIZER_DIR="${SMOKE_ROOT}/tokenizer"
BASE_DIR="${SMOKE_ROOT}/01_base"
SFT_DIR="${SMOKE_ROOT}/02_sft"
ASSISTANT_DIR="${SMOKE_ROOT}/03_dpo"

for path in "$TOKENIZER_DIR" "$BASE_DIR" "$SFT_DIR" "$ASSISTANT_DIR"; do
  if [[ -e "$path" ]]; then
    echo "Smoke output already exists: $path" >&2
    echo "Remove the smoke root explicitly before requesting a clean rerun." >&2
    exit 2
  fi
done

"$PYTHON_BIN" scripts/prepare_base_data.py --profile test
"$PYTHON_BIN" scripts/prepare_sft_data.py --profile test
"$PYTHON_BIN" scripts/prepare_dpo_data.py --profile test
"$PYTHON_BIN" scripts/prepare_smoke_data.py

"$PYTHON_BIN" -m src.train_tokenizer \
  --input data/smoke/pretrain_train.txt \
  --output "$TOKENIZER_DIR" \
  --vocab-size 512 \
  --min-frequency 2 \
  --model-max-length 192

"$PYTHON_BIN" -m src.pretrain \
  --config configs/smoke_llama.json \
  --tokenizer "$TOKENIZER_DIR" \
  --train-data data/smoke/pretrain_train.txt \
  --validation-data data/smoke/pretrain_validation.txt \
  --output "$BASE_DIR" \
  --block-size 64 \
  --batch-size 1 \
  --eval-batch-size 1 \
  --max-train-examples 2 \
  --max-eval-examples 1 \
  --max-steps 1 \
  --device cpu \
  --disable-tqdm

"$PYTHON_BIN" -m src.posttrain_sft \
  --checkpoint "$BASE_DIR" \
  --train-data data/smoke/sft_train.jsonl \
  --validation-data data/smoke/sft_validation.jsonl \
  --output "$SFT_DIR" \
  --max-length 192 \
  --batch-size 1 \
  --eval-batch-size 1 \
  --max-train-examples 2 \
  --max-eval-examples 1 \
  --max-steps 1 \
  --device cpu \
  --disable-tqdm

"$PYTHON_BIN" -m src.posttrain_dpo \
  --checkpoint "$SFT_DIR" \
  --train-data data/smoke/dpo_train.jsonl \
  --validation-data data/smoke/dpo_validation.jsonl \
  --output "$ASSISTANT_DIR" \
  --max-length 192 \
  --batch-size 1 \
  --eval-batch-size 1 \
  --max-train-examples 2 \
  --max-eval-examples 1 \
  --max-steps 1 \
  --device cpu \
  --disable-tqdm

"$PYTHON_BIN" -m src.infer \
  --checkpoint "$ASSISTANT_DIR" \
  --prompt "What is the capital of Australia?" \
  --max-new-tokens 1 \
  --device cpu

"$PYTHON_BIN" -m src.compare_stages \
  --base "$BASE_DIR" \
  --sft "$SFT_DIR" \
  --assistant "$ASSISTANT_DIR" \
  --eval-data data/smoke/eval.jsonl \
  --max-prompts 1 \
  --max-new-tokens 1 \
  --device cpu

echo "Smoke pipeline passed: tokenizer -> 01_base -> 02_sft -> 03_dpo -> inference -> comparison"
