Write-Host "Running ruff..." -ForegroundColor Cyan
ruff check src tests
if ($LASTEXITCODE -ne 0) { exit 1 }

Write-Host "Running mypy..." -ForegroundColor Cyan
mypy src
if ($LASTEXITCODE -ne 0) { exit 1 }

Write-Host "All checks passed." -ForegroundColor Green
