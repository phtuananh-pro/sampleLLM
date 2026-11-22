#!/usr/bin/env pwsh
# Native PowerShell equivalent of run_smoke_pipeline.sh.
[CmdletBinding()]
param(
    [string] $SmokeRoot = $env:SMOKE_ROOT
)

$ErrorActionPreference = "Stop"
$PythonBin = if ($env:PYTHON_BIN) { $env:PYTHON_BIN } else { "python" }
if ([string]::IsNullOrWhiteSpace($SmokeRoot)) {
    $SmokeRoot = "checkpoints/smoke"
}

function Invoke-Python {
    param([string[]] $Arguments)
    & $PythonBin @Arguments
    if ($LASTEXITCODE -ne 0) {
        throw "Python command failed with exit code $LASTEXITCODE`: $PythonBin $($Arguments -join ' ')"
    }
}

$TokenizerDir = Join-Path $SmokeRoot "tokenizer"
$BaseDir = Join-Path $SmokeRoot "01_base"
$SftDir = Join-Path $SmokeRoot "02_sft"
$AssistantDir = Join-Path $SmokeRoot "03_dpo"

# Match the Bash script's learned-state protection: never silently overwrite a
# tokenizer or conceptual checkpoint from a prior run.
foreach ($Path in @($TokenizerDir, $BaseDir, $SftDir, $AssistantDir)) {
    if (Test-Path -LiteralPath $Path) {
        throw "Smoke output already exists: $Path. Remove the smoke root explicitly before a clean rerun."
    }
}

Invoke-Python @("scripts/prepare_base_data.py", "--profile", "test")
Invoke-Python @("scripts/prepare_sft_data.py", "--profile", "test")
Invoke-Python @("scripts/prepare_dpo_data.py", "--profile", "test")
Invoke-Python @("scripts/prepare_smoke_data.py")
Invoke-Python @(
    "-m", "src.train_tokenizer",
    "--input", "data/smoke/pretrain_train.txt",
    "--output", $TokenizerDir,
    "--vocab-size", "512",
    "--min-frequency", "2",
    "--model-max-length", "192"
)
Invoke-Python @(
    "-m", "src.pretrain",
    "--config", "configs/smoke_llama.json",
    "--tokenizer", $TokenizerDir,
    "--train-data", "data/smoke/pretrain_train.txt",
    "--validation-data", "data/smoke/pretrain_validation.txt",
    "--output", $BaseDir,
    "--block-size", "64",
    "--batch-size", "1",
    "--eval-batch-size", "1",
    "--max-train-examples", "2",
    "--max-eval-examples", "1",
    "--max-steps", "1",
    "--device", "cpu",
    "--disable-tqdm"
)
Invoke-Python @(
    "-m", "src.posttrain_sft",
    "--checkpoint", $BaseDir,
    "--train-data", "data/smoke/sft_train.jsonl",
    "--validation-data", "data/smoke/sft_validation.jsonl",
    "--output", $SftDir,
    "--max-length", "192",
    "--batch-size", "1",
    "--eval-batch-size", "1",
    "--max-train-examples", "2",
    "--max-eval-examples", "1",
    "--max-steps", "1",
    "--device", "cpu",
    "--disable-tqdm"
)
Invoke-Python @(
    "-m", "src.posttrain_dpo",
    "--checkpoint", $SftDir,
    "--train-data", "data/smoke/dpo_train.jsonl",
    "--validation-data", "data/smoke/dpo_validation.jsonl",
    "--output", $AssistantDir,
    "--max-length", "192",
    "--batch-size", "1",
    "--eval-batch-size", "1",
    "--max-train-examples", "2",
    "--max-eval-examples", "1",
    "--max-steps", "1",
    "--device", "cpu",
    "--disable-tqdm"
)
Invoke-Python @(
    "-m", "src.infer",
    "--checkpoint", $AssistantDir,
    "--prompt", "What is the capital of Australia?",
    "--max-new-tokens", "1",
    "--device", "cpu"
)
Invoke-Python @(
    "-m", "src.compare_stages",
    "--base", $BaseDir,
    "--sft", $SftDir,
    "--assistant", $AssistantDir,
    "--eval-data", "data/smoke/eval.jsonl",
    "--max-prompts", "1",
    "--max-new-tokens", "1",
    "--device", "cpu"
)

Write-Host "Smoke pipeline passed: tokenizer -> 01_base -> 02_sft -> 03_dpo -> inference -> comparison"
