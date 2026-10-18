param([Parameter(Mandatory=$true)][ValidateSet('api','admin','worker-status')][string]$Target)
$ErrorActionPreference = 'Stop'
$repoRoot = Split-Path -Parent $PSScriptRoot
Push-Location $repoRoot
try {
  switch ($Target) {
    'api' { & uv run --locked --all-packages uvicorn campus_api.main:app --host 127.0.0.1 --port 8000 }
    'admin' { & npm --prefix apps/admin run dev }
    'worker-status' { & uv run --locked --all-packages python -m campus_worker }
  }
  exit $LASTEXITCODE
} finally { Pop-Location }
