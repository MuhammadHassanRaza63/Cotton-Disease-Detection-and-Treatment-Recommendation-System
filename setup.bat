@echo off
REM Setup script for Cotton Disease Detection System

echo.
echo ========================================
echo Cotton Disease AI - Setup Script
echo ========================================
echo.

REM Navigate to project directory
cd /d "%~dp0"

REM Check if Python 3.12 is available
echo [1/5] Checking Python 3.12...
py -3.12 --version >nul 2>&1
if errorlevel 1 (
    echo ERROR: Python 3.12 not found!
    echo Please install Python 3.12 from https://www.python.org/downloads/
    pause
    exit /b 1
)
echo ✓ Python 3.12 found

REM Create virtual environment
echo.
echo [2/5] Creating virtual environment...
if not exist "venv" (
    py -3.12 -m venv venv
    echo ✓ Virtual environment created
) else (
    echo ✓ Virtual environment already exists
)

REM Activate virtual environment
echo.
echo [3/5] Activating virtual environment...
call venv\Scripts\activate.bat

REM Install dependencies
echo.
echo [4/5] Installing dependencies...
pip install -q --upgrade pip
pip install -q -r cotton_disease_project\requirements.txt
echo ✓ Dependencies installed

REM Setup database
echo.
echo [5/5] Setting up database...
cd cotton_disease_project
python manage.py migrate -q
python populate_data.py
cd ..
echo ✓ Database setup complete

echo.
echo ========================================
echo ✓ Setup Complete!
echo ========================================
echo.
echo To start the server, run:
echo   run_server.bat
echo.
echo Then open http://localhost:8000/api/index/ in your browser
echo.
pause
