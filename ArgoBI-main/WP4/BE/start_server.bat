@echo off
echo =====================================
echo Starting AgroBI Backend Server
echo =====================================
echo.

cd /d "%~dp0"

echo Checking Python installation...
python --version
if errorlevel 1 (
    echo ERROR: Python not found!
    pause
    exit /b 1
)

echo.
echo Installing dependencies...
pip install -q fastapi uvicorn google-auth google-oauth2 requests python-dotenv pyodbc

echo.
echo Starting Uvicorn server...
echo Server will be available at: http://localhost:8000
echo API Docs: http://localhost:8000/docs
echo.
echo Press CTRL+C to stop the server
echo =====================================

python -m uvicorn main:app --reload --port 8000

pause
