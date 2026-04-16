@echo off
REM Run server script

echo.
echo ========================================
echo Starting Cotton Disease AI Server
echo ========================================
echo.

cd /d "%~dp0"

REM Activate virtual environment
call venv\Scripts\activate.bat

REM Start Django server
cd cotton_disease_project
echo Server running at: http://localhost:8000/api/index/
echo Press Ctrl+C to stop the server
echo.
python manage.py runserver
