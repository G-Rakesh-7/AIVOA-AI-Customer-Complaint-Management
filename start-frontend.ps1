# Run from project root: .\start-frontend.ps1
Set-Location $PSScriptRoot\frontend
if (-not (Test-Path .\node_modules)) {
    Write-Host "Installing npm packages..."
    npm install
}
Write-Host "Frontend: http://localhost:5173" -ForegroundColor Green
npm run dev
