param(
    [int]$ApiPort = 8000,
    [int]$FrontendPort = 5173
)

$ErrorActionPreference = "Stop"
$root = (Resolve-Path $PSScriptRoot).Path
$backend = Join-Path $root "backend"
$frontend = Join-Path $root "frontend"

if (-not (Get-Command python -ErrorAction SilentlyContinue)) {
    throw "Python is required. Install Python 3.12+ and retry."
}
if (-not (Test-Path (Join-Path $frontend "node_modules"))) {
    throw "Frontend dependencies are missing. Run 'npm install' in frontend first."
}

$env:PYTHONPATH = "."
$env:CHURN_CORS_ORIGINS = "http://localhost:$FrontendPort,http://127.0.0.1:$FrontendPort"

Start-Process python -ArgumentList "-m","uvicorn","app.main:app","--host","127.0.0.1","--port",$ApiPort `
    -WorkingDirectory $backend -WindowStyle Hidden
Start-Process npm -ArgumentList "run","dev","--","--host","127.0.0.1","--port",$FrontendPort `
    -WorkingDirectory $frontend -WindowStyle Hidden

Write-Host "Olist frontend: http://127.0.0.1:$FrontendPort"
Write-Host "Olist API docs: http://127.0.0.1:$ApiPort/docs"
Write-Host "Olist health: http://127.0.0.1:$ApiPort/health"
