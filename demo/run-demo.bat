@echo off
rem SE-Prozess Compliance Control - One-Command-Demo (Windows)
rem Doppelklick genuegt. Synthetische Daten, keine API-Keys.
setlocal
cd /d "%~dp0.."

where py >nul 2>nul
if %errorlevel%==0 (
  set "PY=py -3"
) else (
  where python >nul 2>nul
  if errorlevel 1 (
    echo Python nicht gefunden. Bitte Python 3.10+ von python.org
    echo installieren und "Add python.exe to PATH" ankreuzen.
    pause
    exit /b 1
  )
  set "PY=python"
)

if not exist ".venv\Scripts\python.exe" (
  echo Erstelle virtuelle Umgebung .venv ...
  %PY% -m venv .venv
  if errorlevel 1 ( echo venv fehlgeschlagen & pause & exit /b 1 )
  echo Installiere Abhaengigkeiten (einmalig, Internet noetig) ...
  ".venv\Scripts\python.exe" -m pip install -e .
  if errorlevel 1 ( echo Installation fehlgeschlagen & pause & exit /b 1 )
)

".venv\Scripts\python.exe" demo\run_demo.py %*
echo.
echo Fertig. Bericht: demo\output\demo-report.html
pause
endlocal
