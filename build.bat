@echo off
echo =========================================
echo   Clipboard Manager - Build Script
echo =========================================
echo.

:: Check if Python is installed
python --version >nul 2>&1
if errorlevel 1 (
    echo [ERROR] Python not found. Please install Python from https://python.org
    pause
    exit /b 1
)

:: Install PyInstaller if not present
echo [1/3] Checking PyInstaller...
pip show pyinstaller >nul 2>&1
if errorlevel 1 (
    echo Installing PyInstaller...
    pip install pyinstaller
)

echo [2/3] Building exe...
pyinstaller --onefile --noconsole --icon=icon.ico --name "ClipboardManager" app.py

if errorlevel 1 (
    echo.
    echo [ERROR] Build failed. See above for details.
    pause
    exit /b 1
)

echo [3/3] Copying items.json and icon to dist folder...
copy items.json dist\items.json >nul
copy icon.ico dist\icon.ico >nul

echo.
echo =========================================
echo   BUILD SUCCESSFUL!
echo =========================================
echo.
echo Your app is ready at:
echo   dist\ClipboardManager.exe
echo   dist\items.json
echo.
echo To use: keep both files in the same folder.
echo Edit items.json to customize your buttons.
echo.
pause