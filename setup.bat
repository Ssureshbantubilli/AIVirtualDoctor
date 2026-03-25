@echo off
REM Virtual Doctor - Setup & Run Script (Windows)

echo.
echo 🏥 Virtual Doctor - Setup Script
echo ==================================
echo.

REM Check Python
python --version >nul 2>&1
if errorlevel 1 (
    echo ❌ Python is not installed. Please install Python 3.8 or higher.
    pause
    exit /b 1
)
echo ✅ Python found
echo.

REM Setup Python environment
echo Setting up Python virtual environment...
python -m venv .venv
call .venv\Scripts\activate.bat

REM Install Python dependencies
echo Installing Python dependencies...
pip install -r requirements.txt

REM Check for API key
echo.
echo Checking for OpenAI API key...
if not exist .env (
    echo ⚠️  .env file not found
    echo Please create .env file with:
    echo     OPENAI_API_KEY=your_key_here
    echo.
    set /p api_key=Enter your OpenAI API key:
    (
        echo OPENAI_API_KEY=%api_key%
    ) > .env
    echo ✅ .env file created
) else (
    echo ✅ .env file found
)

REM Frontend setup
echo.
set /p frontend="Setup frontend? (y/n): "
if /i "%frontend%"=="y" (
    cd frontend
    echo Installing frontend dependencies...
    npm install
    echo ✅ Frontend dependencies installed
    cd ..
)

echo.
echo ✅ Setup complete!
echo.
echo To run the application:
echo.
echo Backend (Terminal 1):
echo   .venv\Scripts\activate.bat
echo   python api.py
echo.
echo Frontend (Terminal 2):
echo   cd frontend
echo   npm run dev
echo.
echo Or run CLI version:
echo   .venv\Scripts\activate.bat
echo   python main.py
echo.
pause
