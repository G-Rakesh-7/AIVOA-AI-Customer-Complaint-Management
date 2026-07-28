# Run from project root: .\start-backend.ps1
Set-Location $PSScriptRoot\backend
if (-not (Test-Path .\venv\Scripts\Activate.ps1)) {
    Write-Error "venv not found. Run: cd backend; python -m venv venv; pip install -r requirements.txt"
    exit 1
}
.\venv\Scripts\Activate.ps1
Write-Host "Backend: http://127.0.0.1:8000  |  Docs: http://127.0.0.1:8000/docs" -ForegroundColor Green
uvicorn app.main:app --reload --host 127.0.0.1 --port 8000
