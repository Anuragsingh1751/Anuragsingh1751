@echo off
setlocal
cd /d "%~dp0"

echo ==========================================
echo   Autonomous AI Data Analyst - Launcher
echo ==========================================

echo.
where py >nul 2>nul
if errorlevel 1 (
    echo Python launcher was not found. Install Python 3.11 or add Python to PATH.
    pause
    exit /b 1
)

if not exist ".venv\Scripts\python.exe" (
    echo Creating virtual environment...
    py -3.11 -m venv .venv
    if errorlevel 1 (
        echo Failed to create virtual environment. Ensure Python 3.11 is installed.
        pause
        exit /b 1
    )
)

call ".venv\Scripts\activate.bat"
python -m pip install --upgrade pip
pip install -r requirements.txt
python -m streamlit run app.py
pause
