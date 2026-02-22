@echo off
echo OSRS Bank Organizer - Installation
echo ===================================
echo.

cd /d "%~dp0"

echo Installing Python dependencies...
pip install -r requirements.txt

if %ERRORLEVEL% equ 0 (
    echo.
    echo Installation completed successfully!
    echo.
    echo You can now run the application with:
    echo   run_app.bat
    echo.
) else (
    echo.
    echo Installation failed!
    echo Please ensure Python and pip are installed correctly.
    echo.
)

pause
