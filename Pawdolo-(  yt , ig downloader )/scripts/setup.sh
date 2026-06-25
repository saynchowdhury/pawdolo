#!/bin/bash
# setup.sh - Setup Pawdolo Development Environment (Linux/Mac)

echo ""
echo "========================================"
echo "  🐾 Pawdolo Setup Script"
echo "========================================"
echo ""

# Check Python
if ! command -v python3 &> /dev/null; then
    echo "❌ Python not found. Please install Python 3.10+"
    echo "   Download from: https://python.org"
    exit 1
fi

echo "✅ Python found"
python3 --version

# Check Node.js
if ! command -v node &> /dev/null; then
    echo "❌ Node.js not found. Please install Node.js 18+"
    echo "   Download from: https://nodejs.org"
    exit 1
fi

echo "✅ Node.js found"
node --version

echo ""
echo "========================================"
echo "  Setting up Backend"
echo "========================================"
echo ""

cd backend

if [ -d "venv" ]; then
    echo "ℹ️  Virtual environment exists, skipping creation"
else
    echo "📦 Creating virtual environment..."
    python3 -m venv venv
fi

echo "📦 Activating virtual environment..."
source venv/bin/activate

echo "📦 Installing Python dependencies..."
pip install --upgrade pip
pip install -r requirements.txt

cd ..

echo ""
echo "========================================"
echo "  Setting up Frontend"
echo "========================================"
echo ""

cd frontend

if [ -d "node_modules" ]; then
    echo "ℹ️  node_modules exists, skipping installation"
else
    echo "📦 Installing Node dependencies..."
    npm install
fi

cd ..

echo ""
echo "========================================"
echo "  ✅ Setup Complete!"
echo "========================================"
echo ""
echo "  Next steps:"
echo "  1. Copy .env.example to .env"
echo "  2. Run: ./scripts/start-dev.sh"
echo ""
echo "  Backend:  http://localhost:8000"
echo "  API Docs: http://localhost:8000/docs"
echo "  Frontend: http://localhost:5173"
echo ""
echo "  Agent Team: 10 agents ready"
echo ""
