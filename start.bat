@echo off
REM CyberShield Network - Windows Startup Script

echo =========================================
echo CyberShield Network - Startup Script
echo =========================================

REM Check if Python is installed
python --version >nul 2>&1
if errorlevel 1 (
    echo Error: Python is not installed or not in PATH
    pause
    exit /b 1
)

REM Check if venv exists
if not exist "venv" (
    echo Creating virtual environment...
    python -m venv venv
)

REM Activate virtual environment
call venv\Scripts\activate.bat

REM Install requirements
echo Installing dependencies...
pip install -q -r requirements.txt

REM Start backend
echo.
echo =========================================
echo Starting CyberShield Network Backend...
echo Backend will run on: http://localhost:5000
echo =========================================
echo.

cd backend
start /B python app.py

timeout /t 5 /nobreak

REM Start frontend in new window
echo.
echo =========================================
echo Starting CyberShield Network Frontend...
echo Frontend will run on: http://localhost:8501
echo =========================================
echo.

cd ..\frontend
start cmd /k "streamlit run app.py"

pause
