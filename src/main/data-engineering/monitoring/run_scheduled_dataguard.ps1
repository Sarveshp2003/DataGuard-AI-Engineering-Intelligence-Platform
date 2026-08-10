$ErrorActionPreference = "Stop"

$ProjectRoot = "E:\dataguard-ai"
$VenvScripts = Join-Path $ProjectRoot ".venv\Scripts"
$Pipeline = Join-Path $ProjectRoot "src\main\data-engineering\monitoring\run_dataguard.ps1"

$env:Path = "$VenvScripts;$env:Path"

Set-Location $ProjectRoot

Write-Host "Starting DataGuard scheduled pipeline..."
Write-Host "Python:"
& (Join-Path $VenvScripts "python.exe") --version

Write-Host "dbt:"
& (Join-Path $VenvScripts "dbt.exe") --version

& $Pipeline

if ($LASTEXITCODE -ne 0) {
    Write-Host "DataGuard pipeline FAILED with exit code $LASTEXITCODE"
    exit $LASTEXITCODE
}

Write-Host "DataGuard scheduled pipeline completed successfully."
