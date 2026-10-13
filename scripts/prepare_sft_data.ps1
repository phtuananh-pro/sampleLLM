#!/usr/bin/env pwsh
[CmdletBinding()]
param(
    [ValidateSet('full','test')][string]$Profile='full',
    [ValidateRange(0,100)][int]$GuidePercent=100,
    [int]$Seed=42,
    [switch]$Force
)
$ErrorActionPreference='Stop'; $py=if($env:PYTHON_BIN){$env:PYTHON_BIN}else{'python'}
$argv=@('scripts/prepare_sft_data.py','--profile',$Profile,'--guide-percent',$GuidePercent,'--seed',$Seed); if($Force){$argv+='--force'}; & $py @argv; if($LASTEXITCODE){throw "prepare_sft_data failed ($LASTEXITCODE)"}
