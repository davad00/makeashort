@echo off
echo MakeAShort - AI Video Analysis Tool
echo ===================================
echo.

REM Change to script directory
cd /d "%~dp0"

REM Check if Python is available
py --version >nul 2>&1
if errorlevel 1 (
    echo Python is not installed or not in PATH
    echo.
    echo Please install Python from: https://www.python.org/downloads/
    echo Make sure to check "Add Python to PATH" during installation
    pause
    exit /b 1
)

REM Run the launcher
py launch_gui.py

REM Keep window open if there was an error
if errorlevel 1 (
    echo.
    echo Application ended with an error
    pause
)
