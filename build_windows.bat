@echo off
REM Copyright (c) 2025 jmenichole
REM All rights reserved.

REM Build script for Windows EXE distribution
REM Usage: build_windows.bat

setlocal

set SCRIPT_DIR=%~dp0
cd /d "%SCRIPT_DIR%"

set APP_NAME=DegenPing
set VERSION=1.0.0
set EXE_NAME=%APP_NAME%-%VERSION%-Windows

echo 🔨 Building %APP_NAME% %VERSION% for Windows...

REM Check for pyinstaller
pip show pyinstaller >nul 2>&1
if errorlevel 1 (
    echo Installing pyinstaller...
    pip install pyinstaller
)

REM Clean previous builds
echo 🧹 Cleaning previous builds...
if exist build rmdir /s /q build
if exist dist rmdir /s /q dist
if exist "%EXE_NAME%.exe" del "%EXE_NAME%.exe"

REM Create the executable
echo 📦 Creating Windows executable...
pyinstaller --onefile --windowed --name "%APP_NAME%" --add-data "degenping;degenping" degenping\__main__.py

if not exist "dist\%APP_NAME%.exe" (
    echo ❌ Error: Executable not created
    exit /b 1
)

echo 💿 Creating archive...
REM Create a ZIP with the executable and README
powershell -Command "Compress-Archive -Path 'dist\%APP_NAME%.exe', 'README.md', 'LICENSE.txt' -DestinationPath '%EXE_NAME%.zip' -Force"

echo.
echo ✅ Build complete!
echo    Output: %EXE_NAME%.exe (in dist folder)
echo           %EXE_NAME%.zip
echo.
echo 📝 Next steps:
echo    1. Sign the EXE: signtool sign /fd SHA256 /tr http://timestamp.digicert.com /td SHA256 /a dist\%APP_NAME%.exe
echo    2. Upload to Gumroad for distribution
echo.
echo ⚠️  Note: Tesseract OCR must be installed separately on the end user's system.
echo    Download from: https://github.com/UB-Mannheim/tesseract/wiki

endlocal
pause

