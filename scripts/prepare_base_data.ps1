#!/usr/bin/env pwsh
[CmdletBinding()]
param([ValidateSet('full','test')][string]$Profile='full',[switch]$Force)
$ErrorActionPreference='Stop'; $py=if($env:PYTHON_BIN){$env:PYTHON_BIN}else{'python'}
$argv=@('scripts/prepare_base_data.py','--profile',$Profile); if($Force){$argv+='--force'}; & $py @argv; if($LASTEXITCODE){throw "prepare_base_data failed ($LASTEXITCODE)"}
