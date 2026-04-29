@echo off
REM Quick Development Setup - Windows

echo Setting up CyberShield Network development environment...

REM Create venv using Python 3.10 if available
where python3.10 >nul 2>&1
if %ERRORLEVEL%==0 (
	python3.10 -m venv .venv
	call .venv\Scripts\activate.bat
) else (
	python -m venv .venv
	call .venv\Scripts\activate.bat
)

REM Install dependencies
python -m pip install --upgrade pip
pip install -r requirements.txt

echo.
echo =========================================
echo Setup Complete!
echo =========================================
echo.
echo To start the system:
echo   - Windows: run start.bat
echo   - Linux/macOS: run start.sh
echo.
echo Or manually:
echo   1. Activate venv: .\.venv\Scripts\activate.bat
echo   2. Backend: cd backend && python app.py
echo   3. Frontend: cd frontend && streamlit run app.py
echo.
