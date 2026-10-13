#!/usr/bin/env pwsh
$ErrorActionPreference='Stop'
& "$PSScriptRoot/prepare_base_data.ps1" @args
& "$PSScriptRoot/prepare_sft_data.ps1" @args
& "$PSScriptRoot/prepare_dpo_data.ps1" @args
