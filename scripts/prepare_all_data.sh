#!/usr/bin/env bash
set -euo pipefail
bash scripts/prepare_base_data.sh "$@"
bash scripts/prepare_sft_data.sh "$@"
bash scripts/prepare_dpo_data.sh "$@"
