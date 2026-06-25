@echo off
REM start-dev.bat - Start Pawdolo Development Server (Windows)

echo.
echo ========================================
echo   🐾 Pawdolo Development Server
echo ========================================
echo.

REM Check Python
where python >nul 2>&1
if %errorlevel% neq 0 (
    echo ❌ Python not found. Please install Python 3.10+
    exit /b 1
)

REM Check Node.js
where node >nul 2>&1
if %errorlevel% neq 0 (
    echo ❌ Node.js not found. Please install Node.js 18+
    exit /b 1
)

echo ✅ Prerequisites check passed
echo.

REM Start Backend
echo 🚀 Starting Backend Server...
echo    URL: http://localhost:8000
echo    API Docs: http://localhost:8000/docs
echo.
start "Pawdolo Backend" cmd /k "cd backend && .\venv\Scripts\activate && uvicorn app.main:app --reload --host 0.0.0.0 --port 8000"

REM Wait for backend to start
echo    Waiting for backend to start...
timeout /t 3 /nobreak >nul

REM Start Frontend
echo 🚀 Starting Frontend Server...
echo    URL: http://localhost:5173
echo.
start "Pawdolo Frontend" cmd /k "cd frontend && npm run dev"

echo.
echo ========================================
echo   ✅ Development Servers Started!
echo ========================================
echo.
echo   Backend:  http://localhost:8000
echo   API Docs: http://localhost:8000/docs
echo   Frontend: http://localhost:5173
echo.
echo   Agent Team: 10 agents loaded
echo.
echo   Press any key to stop all servers...
pause >nul

echo.
echo 🛑 Stopping servers...
taskkill /F /FI "WindowTitle eq Pawdolo Backend*" 2>nul
taskkill /F /FI "WindowTitle eq Pawdolo Frontend*" 2>nul
echo   Servers stopped.
echo.
