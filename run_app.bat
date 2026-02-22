@echo off
echo OSRS Bank Organizer
echo ===================
echo.
echo Starting application...
echo.

cd /d "%~dp0"
python src\main.py

if %ERRORLEVEL% neq 0 (
    echo.
    echo Error: Application failed to start.
    echo Please ensure all dependencies are installed:
    echo   pip install -r requirements.txt
    pause
)
