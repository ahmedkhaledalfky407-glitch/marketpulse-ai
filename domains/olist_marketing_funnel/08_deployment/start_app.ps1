$ErrorActionPreference = "Stop"
$DeploymentRoot = $PSScriptRoot
$BackendRoot = Join-Path $DeploymentRoot "backend"
$FrontendRoot = Join-Path $DeploymentRoot "frontend"

if (-not (Get-Command python -ErrorAction SilentlyContinue)) {
    throw "Python is not available on PATH. Install Python 3.11+ and retry."
}
$FrontendBuild = Join-Path $FrontendRoot "dist\index.html"
$NpmCommand = Get-Command npm.cmd -ErrorAction SilentlyContinue
if ((-not (Test-Path $FrontendBuild)) -and (-not $NpmCommand)) {
    # Keep the portable runtime in the short system temp path because deeply nested
    # repository paths can exceed Windows' legacy extraction limit inside npm docs.
    $RuntimeRoot = Join-Path $env:TEMP "marketing-funnel-node"
    $NodeVersion = "24.18.0"
    $NodeFolder = Join-Path $RuntimeRoot "node-v$NodeVersion-win-x64"
    $PortableNpm = Join-Path $NodeFolder "npm.cmd"
    if (-not (Test-Path $PortableNpm)) {
        New-Item -ItemType Directory -Path $RuntimeRoot -Force | Out-Null
        $NodeArchive = Join-Path $RuntimeRoot "node.zip"
        Write-Host "Node.js was not found. Downloading the official portable LTS runtime..." -ForegroundColor Yellow
        Invoke-WebRequest -Uri "https://nodejs.org/dist/v$NodeVersion/node-v$NodeVersion-win-x64.zip" -OutFile $NodeArchive
        Expand-Archive -LiteralPath $NodeArchive -DestinationPath $RuntimeRoot -Force
        Remove-Item -LiteralPath $NodeArchive
    }
    $env:PATH = "$NodeFolder;$env:PATH"
    $NpmCommand = Get-Command npm.cmd -ErrorAction Stop
}
if ((-not (Test-Path $FrontendBuild)) -and (-not (Test-Path (Join-Path $FrontendRoot "node_modules")))) {
    Push-Location $FrontendRoot
    try { & $NpmCommand.Source install } finally { Pop-Location }
}
if (-not (Test-Path $FrontendBuild)) {
    Push-Location $FrontendRoot
    try { & $NpmCommand.Source run build } finally { Pop-Location }
}

$BackendCommand = "Set-Location '$BackendRoot'; python -m uvicorn app.main:app --host 127.0.0.1 --port 8000"

Start-Process powershell -ArgumentList "-NoExit", "-Command", $BackendCommand

Write-Host "Marketing Funnel is starting..." -ForegroundColor Cyan
Write-Host "App: http://127.0.0.1:8000"
Write-Host "API docs: http://127.0.0.1:8000/docs"

for ($Attempt = 1; $Attempt -le 30; $Attempt++) {
    try {
        $Health = Invoke-RestMethod "http://127.0.0.1:8000/api/health" -TimeoutSec 2
        if ($Health.status -eq "healthy") {
            Start-Process "http://127.0.0.1:8000"
            Write-Host "Marketing Funnel is ready." -ForegroundColor Green
            exit 0
        }
    } catch {
        Start-Sleep -Seconds 1
    }
}
throw "Marketing Funnel did not start within 30 seconds. Check the backend window for details."
