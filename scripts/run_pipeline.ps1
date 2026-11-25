#!/usr/bin/env pwsh
[CmdletBinding()]
param(
    [Alias('Stage')][ValidateSet('all', 'cpt', 'cpt+sft', 'sft', 'sft+dpo', 'dpo')][string]$Stages = 'all',
    [ValidateSet('full', 'test')][string]$Profile = 'test',
    [ValidateSet('FR', 'VN', 'US')][string[]]$Countries = @('FR', 'VN', 'US'),
    [ValidateSet('auto', 'cuda', 'cpu')][string]$Device = 'auto',
    [double]$SftEpochs = 1,
    [switch]$SftEpochCheckpoints,
    [switch]$ForceData,
    [switch]$OverwriteCheckpoints,
    [switch]$SkipCompare
)

$ErrorActionPreference = "Stop"
$PythonBin = if ($env:PYTHON_BIN) { $env:PYTHON_BIN } else { "python" }

function Invoke-Python {
    param([string[]] $Arguments)
    & $PythonBin @Arguments
    if ($LASTEXITCODE -ne 0) {
        throw "Python command failed with exit code $LASTEXITCODE`: $PythonBin $($Arguments -join ' ')"
    }
}

$arguments = @("scripts/run_pipeline.py", "--stages", $Stages, "--profile", $Profile, "--device", $Device, "--sft-epochs", $SftEpochs.ToString([System.Globalization.CultureInfo]::InvariantCulture), "--countries") + $Countries
if ($SftEpochCheckpoints) { $arguments += "--sft-epoch-checkpoints" }
if ($ForceData) { $arguments += "--force-data" }
if ($OverwriteCheckpoints) { $arguments += "--overwrite-checkpoints" }
if ($SkipCompare) { $arguments += "--skip-compare" }
Invoke-Python $arguments
