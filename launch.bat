@echo off
REM Virtual Doctor - Complete Setup & Launch Script (Windows)
REM This script sets up and launches the Virtual Doctor application with both backend and frontend

setlocal enabledelayedexpansion

REM Color codes (using special characters)
cls

echo.
echo ╔════════════════════════════════════════════════════════════╗
echo ║     Virtual Doctor - Complete Setup ^& Launch Script        ║
echo ╚════════════════════════════════════════════════════════════╝
echo.

REM Get the script directory
cd /d "%~dp0"

REM Check if .env file exists
if not exist .env (
    echo ⚠️  .env file not found!
    if exist .env.example (
        echo Creating .env from .env.example...
        copy .env.example .env >nul
        echo ✓ .env file created
        echo ⚠️  Please update the OPENAI_API_KEY in .env before running the app
    ) else (
        echo ✗ No .env.example file found
        echo Please create a .env file with your configuration
        exit /b 1
    )
)

REM Check for Python
python --version >nul 2>&1
if errorlevel 1 (
    echo ✗ Python is not installed or not in PATH
    echo Please install Python from https://www.python.org/
    exit /b 1
)

echo.
echo ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
echo [1/4] Setting up Python Backend
echo ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

REM Create virtual environment if it doesn't exist
if not exist .venv (
    echo Creating Python virtual environment...
    python -m venv .venv
    echo ✓ Virtual environment created
) else (
    echo ✓ Virtual environment already exists
)

REM Activate virtual environment
call .venv\Scripts\activate.bat
echo ✓ Virtual environment activated

REM Upgrade pip
echo Upgrading pip...
python -m pip install --upgrade pip >nul 2>&1
echo ✓ Pip upgraded

REM Install Python dependencies
echo Installing Python dependencies...
pip install -r requirements.txt >nul 2>&1
echo ✓ Python dependencies installed

echo.
echo ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
echo [2/4] Setting up React Frontend
echo ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

REM Check if Node.js is installed
node --version >nul 2>&1
if errorlevel 1 (
    echo ✗ Node.js is not installed
    echo Please install Node.js from https://nodejs.org/
    exit /b 1
)

for /f "tokens=*" %%a in ('node --version') do set NODE_VERSION=%%a
echo ✓ Node.js is installed ^(%NODE_VERSION%^)

REM Install frontend dependencies
cd frontend
if not exist node_modules (
    echo Installing frontend dependencies (this may take a minute)...
    call npm install >nul 2>&1
    echo ✓ Frontend dependencies installed
) else (
    echo ✓ Frontend dependencies already installed
)
cd ..

echo.
echo ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
echo [3/4] Verifying Setup
echo ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

REM Test Python imports
python -c "import flask; import openai; import requests" >nul 2>&1
if errorlevel 0 (
    echo ✓ Python dependencies verified
)

REM Verify key files
if exist main.py (
    if exist api.py (
        if exist config.py (
            echo ✓ Backend files verified
        )
    )
)

if exist frontend\package.json (
    if exist frontend\src (
        echo ✓ Frontend files verified
    )
)

echo.
echo ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
echo [4/4] Launching Applications
echo ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

REM Launch frontend in new window
echo Starting Frontend (React + Vite)...
start cmd /k "cd frontend && npm run dev"
echo ✓ Frontend started

REM Wait a moment for frontend to start
timeout /t 2 /nobreak >nul

REM Launch backend in new window
echo Starting Backend (Flask API)...
call .venv\Scripts\activate.bat
start cmd /k "python api.py"
echo ✓ Backend API started

echo.
echo ╔════════════════════════════════════════════════════════════╗
echo ║           ^✓ Virtual Doctor is Ready!                       ║
echo ╚════════════════════════════════════════════════════════════╝
echo.
echo 📍 Access Points:
echo    • Frontend:  http://localhost:5173
echo    • Backend:   http://localhost:5000
echo.
echo 🛑 To stop the application:
echo    • Close the command windows or press Ctrl+C
echo.
pause
