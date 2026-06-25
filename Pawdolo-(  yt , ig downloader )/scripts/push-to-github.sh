#!/bin/bash
# push-to-github.sh - Push Pawdolo to GitHub (Linux/Mac)

echo ""
echo "========================================"
echo "  🐾 Push Pawdolo to GitHub"
echo "========================================"
echo ""

# Check if Git is installed
if ! command -v git &> /dev/null; then
    echo "❌ Git is not installed!"
    echo ""
    echo "   Please install Git:"
    echo "   - Ubuntu/Debian: sudo apt install git"
    echo "   - Fedora: sudo dnf install git"
    echo "   - Mac: xcode-select --install"
    echo ""
    exit 1
fi

echo "✅ Git found"
git --version
echo ""

# Check if already initialized
if [ -d ".git" ]; then
    echo "ℹ️  Git repository already initialized"
else
    echo "📦 Initializing Git repository..."
    git init
fi

echo ""
echo "📝 Adding all files to Git..."
git add .

echo ""
echo "💾 Creating initial commit..."
git commit -m "feat: Initial Pawdolo project setup with 10-agent team

- 10 specialized development agents packaged as skills
- Backend: FastAPI with yt-dlp integration ready
- Frontend: Electron + React + TypeScript setup
- Agent team auto-activation based on prompts
- Complete project scaffolding and documentation
- CI/CD pipeline configuration
- Docker development environment

Agents:
- Product Manager
- Technical Architect
- Backend Lead
- Frontend Lead
- DevOps Engineer
- QA Lead
- Security Engineer
- UI/UX Designer
- Data Engineer
- Scrum Master

Signed-off-by: Pawdolo Team"

echo ""
echo "📡 Setting remote repository..."
git remote add origin https://github.com/saynchowdhury/pawdolo.git 2>/dev/null
if [ $? -ne 0 ]; then
    echo "ℹ️  Remote already exists, updating URL..."
    git remote set-url origin https://github.com/saynchowdhury/pawdolo.git
fi

echo ""
echo "🚀 Pushing to GitHub..."
echo "   Repository: https://github.com/saynchowdhury/pawdolo"
echo ""
echo "   ⚠️  You will be prompted for GitHub credentials"
echo "   💡 Tip: Use a Personal Access Token (PAT) instead of password"
echo "   💡 Generate PAT at: https://github.com/settings/tokens"
echo ""

git branch -M main
git push -u origin main

if [ $? -ne 0 ]; then
    echo ""
    echo "❌ Push failed! Possible solutions:"
    echo ""
    echo "   1. Make sure repository exists: https://github.com/saynchowdhury/pawdolo"
    echo "   2. Use Personal Access Token: https://github.com/settings/tokens"
    echo "   3. Check your internet connection"
    echo ""
    exit 1
fi

echo ""
echo "========================================"
echo "  ✅ Successfully pushed to GitHub!"
echo "========================================"
echo ""
echo "  🌐 Repository: https://github.com/saynchowdhury/pawdolo"
echo ""
echo "  Next steps:"
echo "  1. Visit the repository on GitHub"
echo "  2. Add repository description and topics"
echo "  3. Enable GitHub Actions for CI/CD"
echo "  4. Add .env file with your credentials (never commit .env!)"
echo ""
