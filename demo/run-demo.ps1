# SE-Prozess Compliance Control - One-Command-Demo (PowerShell)
# Aufruf:  powershell -ExecutionPolicy Bypass -File demo\run-demo.ps1
# Synthetische Daten, keine API-Keys, kein Netzwerk nach Installation.
$ErrorActionPreference = "Stop"
Set-Location (Join-Path $PSScriptRoot "..")

$py = $null
if (Get-Command py -ErrorAction SilentlyContinue) { $py = @("py", "-3") }
elseif (Get-Command python -ErrorAction SilentlyContinue) { $py = @("python") }
else {
    Write-Host "Python nicht gefunden. Bitte Python 3.10+ von python.org installieren (PATH ankreuzen)."
    exit 1
}

if (-not (Test-Path ".venv\Scripts\python.exe")) {
    Write-Host "Erstelle .venv und installiere Abhaengigkeiten (einmalig) ..."
    & $py[0] $py[1..($py.Count-1)] -m venv .venv
    & ".venv\Scripts\python.exe" -m pip install -e .
}

& ".venv\Scripts\python.exe" demo\run_demo.py @args
Write-Host "`nFertig. Bericht: demo\output\demo-report.html"
