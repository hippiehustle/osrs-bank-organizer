@echo off
echo ================================================
echo OSRS Bank Organizer - Git Repository Setup
echo ================================================
echo.

cd /d "%~dp0"

echo Step 1: Initializing Git repository...
git init

echo.
echo Step 2: Adding all files...
git add .

echo.
echo Step 3: Creating initial commit...
git commit -m "Initial commit: Complete OSRS Bank Organizer v1.0.0

- Full bank organization system with 5 methods
- Comprehensive anti-ban system
- Modern PyQt5 GUI interface
- Preset save/load system
- Complete documentation (4,500+ lines)
- Test suite included
- Production-ready code (4,000+ lines)

Features:
- Category/value/alphabetical/compact/grouped sorting
- Human-like behavior simulation
- Memory read/write with verification
- Dark/light themes
- Real-time progress tracking
- Backup and recovery system

For local OSRS private servers only - Educational purposes."

echo.
echo ================================================
echo Git repository initialized successfully!
echo ================================================
echo.
echo Next steps:
echo.
echo 1. Create a new repository on GitHub:
echo    - Go to https://github.com/new
echo    - Name: osrs-bank-organizer
echo    - Description: Bank organization tool for local OSRS private servers
echo    - Make it Public or Private
echo    - DON'T initialize with README (we have one)
echo    - Click "Create repository"
echo.
echo 2. Link this local repo to GitHub:
echo    git remote add origin https://github.com/YOUR_USERNAME/osrs-bank-organizer.git
echo.
echo 3. Push to GitHub:
echo    git branch -M main
echo    git push -u origin main
echo.
echo Replace YOUR_USERNAME with your actual GitHub username
echo.

pause
