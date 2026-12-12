@echo off
cd /d "%~dp0"
if not exist ".venv\\Scripts\\python.exe" (
    py -3.11 -m venv .venv
    if errorlevel 1 py -3 -m venv .venv
)
".venv\\Scripts\\python.exe" -m pip install -e .
if errorlevel 1 pause
if not exist ".env" (
    copy ".env.example" ".env" >nul
    echo Created .env. Add your xAI API key, then run run.bat again.
    notepad ".env"
    pause
    exit /b 1
)
".venv\\Scripts\\python.exe" -m aiman.cli
pause
