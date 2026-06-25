#!/bin/bash
# start-dev.sh - Start Pawdolo Development Server (Linux/Mac)

echo ""
echo "========================================"
echo "  🐾 Pawdolo Development Server"
echo "========================================"
echo ""

# Check Python
if ! command -v python3 &> /dev/null; then
    echo "❌ Python not found. Please install Python 3.10+"
    exit 1
fi

# Check Node.js
if ! command -v node &> /dev/null; then
    echo "❌ Node.js not found. Please install Node.js 18+"
    exit 1
fi

echo "✅ Prerequisites check passed"
echo ""

# Function to cleanup on exit
cleanup() {
    echo ""
    echo "🛑 Stopping servers..."
    kill $BACKEND_PID $FRONTEND_PID 2>/dev/null
    echo "   Servers stopped."
    echo ""
    exit 0
}

# Set trap for cleanup
trap cleanup SIGINT SIGTERM

# Start Backend
echo "🚀 Starting Backend Server..."
echo "   URL: http://localhost:8000"
echo "   API Docs: http://localhost:8000/docs"
echo ""

cd backend
if [ ! -d "venv" ]; then
    echo "⚠️  Virtual environment not found. Run setup first."
    echo "   python -m venv venv && source venv/bin/activate && pip install -r requirements.txt"
    exit 1
fi

source venv/bin/activate
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000 &
BACKEND_PID=$!
cd ..

# Wait for backend to start
echo "   Waiting for backend to start..."
sleep 3

# Start Frontend
echo "🚀 Starting Frontend Server..."
echo "   URL: http://localhost:5173"
echo ""

cd frontend
npm run dev &
FRONTEND_PID=$!
cd ..

echo ""
echo "========================================"
echo "  ✅ Development Servers Started!"
echo "========================================"
echo ""
echo "  Backend:  http://localhost:8000"
echo "  API Docs: http://localhost:8000/docs"
echo "  Frontend: http://localhost:5173"
echo ""
echo "  Agent Team: 10 agents loaded"
echo ""
echo "  Press Ctrl+C to stop all servers"
echo ""

# Wait for processes
wait
