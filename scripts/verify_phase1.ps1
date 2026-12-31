Write-Host "Verifying Phase 1..." -ForegroundColor Cyan
Push-Location backend
.\.venv\Scripts\pytest.exe -v
if ($LASTEXITCODE -ne 0) { Pop-Location; exit $LASTEXITCODE }
Pop-Location

Push-Location frontend
npm test
if ($LASTEXITCODE -ne 0) { Pop-Location; exit $LASTEXITCODE }
npm run build
if ($LASTEXITCODE -ne 0) { Pop-Location; exit $LASTEXITCODE }
Pop-Location

Write-Host "Phase 1 verification passed!" -ForegroundColor Green
