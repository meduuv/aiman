@echo off
cd /d "%~dp0"
if not exist ".venv\Scripts\python.exe" (
    py -3.11 -m venv .venv
    if errorlevel 1 py -3 -m venv .venv
)
if not exist ".venv\Scripts\python.exe" (
    echo Python 3.11 or newer is required.
    pause
    exit /b 1
)
if not exist ".env" (
    copy ".env.example" ".env" >nul
    echo Add your xAI API key to .env, save it, and run run.bat again.
    notepad ".env"
    pause
    exit /b 1
)
".venv\Scripts\python.exe" -m pip install -e .
if errorlevel 1 (
    pause
    exit /b 1
)
".venv\Scripts\python.exe" -m aiman.cli
pause
