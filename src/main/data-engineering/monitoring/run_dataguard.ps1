$ErrorActionPreference = "Stop"

# ============================================================
# DATAGUARD AI - SCHEDULED MONITORING
# ============================================================

$ProjectRoot = "E:\dataguard-ai"

$Python = "E:\dataguard-ai\.venv\Scripts\python.exe"

$Script = "E:\dataguard-ai\src\main\data-engineering\monitoring\scripts\run_dataguard.py"

$DbtProject = "E:\dataguard-ai\src\main\data-engineering\dbt\dataguard"


# ============================================================
# VALIDATION
# ============================================================

if (-not (Test-Path -LiteralPath $ProjectRoot)) {
    Write-Host "ERROR: Project root not found:"
    Write-Host $ProjectRoot
    exit 1
}

if (-not (Test-Path -LiteralPath $Python)) {
    Write-Host "ERROR: Python executable not found:"
    Write-Host $Python
    exit 1
}

if (-not (Test-Path -LiteralPath $Script)) {
    Write-Host "ERROR: Pipeline script not found:"
    Write-Host $Script
    exit 1
}

if (-not (Test-Path -LiteralPath $DbtProject)) {
    Write-Host "ERROR: dbt project not found:"
    Write-Host $DbtProject
    exit 1
}


# ============================================================
# START
# ============================================================

Set-Location -LiteralPath $ProjectRoot

Write-Host ""
Write-Host "============================================"
Write-Host "DATAGUARD AI - SCHEDULED MONITORING"
Write-Host "============================================"
Write-Host ""
Write-Host "Started: $(Get-Date)"
Write-Host ""
Write-Host "Project root:"
Write-Host $ProjectRoot
Write-Host ""
Write-Host "dbt project:"
Write-Host $DbtProject
Write-Host ""
Write-Host "Python:"
Write-Host $Python
Write-Host ""
Write-Host "Pipeline:"
Write-Host $Script
Write-Host ""


# ============================================================
# RUN PIPELINE
# ============================================================

& $Python $Script

$ExitCode = $LASTEXITCODE


# ============================================================
# FINAL STATUS
# ============================================================

Write-Host ""

if ($ExitCode -ne 0) {
    Write-Host "DATAGUARD MONITORING FAILED"
    Write-Host "Exit code: $ExitCode"
    Write-Host "Finished: $(Get-Date)"
    exit $ExitCode
}

Write-Host "DATAGUARD MONITORING COMPLETED"
Write-Host "Finished: $(Get-Date)"

exit 0
