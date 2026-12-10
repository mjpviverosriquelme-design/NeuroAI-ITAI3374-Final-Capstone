param([Parameter(Mandatory=$true)][string]$Archive)
$ErrorActionPreference = 'Stop'
$root = Split-Path (Split-Path $PSScriptRoot -Parent) -Parent
if (-not (Test-Path -LiteralPath $Archive -PathType Leaf)) { throw 'EEG archive not found.' }
$env:EEG_ARCHIVE = (Resolve-Path -LiteralPath $Archive).Path
Push-Location $root
try {
    python -m streamlit run 12_Reproducibility/neuroai_integrated_app.py --server.address 127.0.0.1
    if ($LASTEXITCODE -ne 0) { throw "Streamlit exited with code $LASTEXITCODE" }
} finally { Pop-Location }
