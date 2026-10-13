#!/usr/bin/env pwsh
[CmdletBinding()]
param([Parameter(ValueFromRemainingArguments=$true)][string[]]$Arguments)
$ErrorActionPreference = 'Stop'
$py = if ($env:PYTHON_BIN) { $env:PYTHON_BIN } else { 'python' }
& $py -m src.retrieve_guide @Arguments
if ($LASTEXITCODE -ne 0) { throw "retrieval command failed ($LASTEXITCODE)" }
