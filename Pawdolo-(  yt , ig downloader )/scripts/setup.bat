@echo off
REM setup.bat - Setup Pawdolo Development Environment (Windows)

echo.
echo ========================================
echo   🐾 Pawdolo Setup Script
echo ========================================
echo.

REM Check Python
where python >nul 2>&1
if %errorlevel% neq 0 (
    echo ❌ Python not found. Please install Python 3.10+
    echo    Download from: https://python.org
    exit /b 1
)

echo ✅ Python found
python --version

REM Check Node.js
where node >nul 2>&1
if %errorlevel% neq 0 (
    echo ❌ Node.js not found. Please install Node.js 18+
    echo    Download from: https://nodejs.org
    exit /b 1
)

echo ✅ Node.js found
node --version

echo.
echo ========================================
echo   Setting up Backend
echo ========================================
echo.

cd backend

if exist venv (
    echo ℹ️  Virtual environment exists, skipping creation
) else (
    echo 📦 Creating virtual environment...
    python -m venv venv
)

echo 📦 Activating virtual environment...
call venv\Scripts\activate

echo 📦 Installing Python dependencies...
pip install --upgrade pip
pip install -r requirements.txt

cd ..

echo.
echo ========================================
echo   Setting up Frontend
echo ========================================
echo.

cd frontend

if exist node_modules (
    echo ℹ️  node_modules exists, skipping installation
) else (
    echo 📦 Installing Node dependencies...
    call npm install
)

cd ..

echo.
echo ========================================
echo   ✅ Setup Complete!
echo ========================================
echo.
echo   Next steps:
echo   1. Copy .env.example to .env
echo   2. Run: scripts\start-dev.bat
echo.
echo   Backend: http://localhost:8000
echo   API Docs: http://localhost:8000/docs
echo   Frontend: http://localhost:5173
echo.
echo   Agent Team: 10 agents ready
echo.

pause
