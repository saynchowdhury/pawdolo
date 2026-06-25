@echo off
REM commit-and-push.bat - Complete Git Commit & Push for Pawdolo

echo.
echo ========================================
echo   🐾 Pawdolo - Commit & Push to GitHub
echo ========================================
echo.

REM Check Git
where git >nul 2>&1
if %errorlevel% neq 0 (
    echo.
    echo ❌ Git is NOT installed!
    echo.
    echo    Please install Git first:
    echo.
    echo    Option 1: Using winget (recommended)
    echo    winget install Git.Git
    echo.
    echo    Option 2: Download from website
    echo    https://git-scm.com/download/win
    echo.
    pause
    exit /b 1
)

echo ✅ Git is installed
git --version
echo.

REM Initialize
echo 📦 Step 1: Initializing Git repository...
if not exist .git (
    git init
    echo    ✓ Repository initialized
) else (
    echo    ℹ Already initialized
)
echo.

REM Add files
echo 📝 Step 2: Adding all files...
git add .
echo    ✓ All files staged
echo.

REM Commit
echo 💾 Step 3: Creating commit...
git commit -m "feat: Complete Pawdolo setup with 10-agent development team

🎯 PROJECT: YouTube & Instagram Downloader
👥 TEAM: 10 Specialized AI Agents

📦 WHAT'S INCLUDED:

✅ Agent Team (10 Skills):
   • Product Manager - Requirements & Planning
   • Technical Architect - System Design
   • Backend Lead - FastAPI + yt-dlp
   • Frontend Lead - React + Electron
   • DevOps Engineer - CI/CD & Docker
   • QA Lead - Testing & Automation
   • Security Engineer - Security Audit
   • UI/UX Designer - Wireframes & Design
   • Data Engineer - Data Architecture
   • Scrum Master - Sprint Coordination

✅ Backend (Python/FastAPI):
   • Download API endpoints
   • URL extractor (YouTube & Instagram)
   • yt-dlp integration ready
   • SQLite database setup
   • Agent team middleware
   • Auto-agent activation

✅ Frontend (Electron/React/TS):
   • Project structure ready
   • Component architecture
   • State management (Zustand)
   • TailwindCSS styling

✅ Documentation:
   • README.md
   • TEAM_STRUCTURE.md
   • Agent reports (10 files)
   • Localhost setup guide
   • GitHub push guide

✅ Scripts:
   • setup.bat/sh - Environment setup
   • start-dev.bat/sh - Development server
   • push-to-github.bat/sh - Push to GitHub
   • agent_team.py - Agent management

✅ Configuration:
   • .agents.json - Agent team config
   • .agents.toml - Agent settings
   • .env.example - Environment template
   • package.json - Frontend deps
   • requirements.txt - Backend deps

🚀 READY TO DEVELOP!

Signed-off-by: Pawdolo Team <team@pawdolo.dev>"

if %errorlevel% neq 0 (
    echo    ℹ Commit may have failed (nothing to commit or already committed)
) else (
    echo    ✓ Commit created successfully
)
echo.

REM Set remote
echo 📡 Step 4: Setting remote repository...
git remote remove origin 2>nul
git remote add origin https://github.com/saynchowdhury/pawdolo.git
echo    ✓ Remote set to: https://github.com/saynchowdhury/pawdolo
echo.

REM Rename branch
echo 🌿 Step 5: Renaming branch to main...
git branch -M main
echo    ✓ Branch renamed to 'main'
echo.

REM Push
echo 🚀 Step 6: Pushing to GitHub...
echo.
echo    ⚠️  AUTHENTICATION REQUIRED:
echo.
echo    You will be asked for GitHub credentials.
echo.
echo    💡 RECOMMENDED: Use Personal Access Token (PAT)
echo       1. Go to: https://github.com/settings/tokens
echo       2. Click 'Generate new token (classic)'
echo       3. Select scopes: repo, workflow
echo       4. Generate and copy the token
echo       5. Use token as password when prompted
echo.
echo    Press any key to continue to push...
pause >nul

git push -u origin main --force

if %errorlevel% neq 0 (
    echo.
    echo ❌ Push failed!
    echo.
    echo    Common solutions:
    echo.
    echo    1. Make sure repo exists:
    echo       https://github.com/saynchowdhury/pawdolo
    echo.
    echo    2. Create repo if it doesn't exist:
    echo       https://github.com/new
    echo       Name: pawdolo
    echo       Owner: saynchowdhury
    echo.
    echo    3. Use Personal Access Token:
    echo       https://github.com/settings/tokens
    echo.
    echo    4. Try SSH instead:
    echo       git remote set-url origin git@github.com:saynchowdhury/pawdolo.git
    echo       git push -u origin main
    echo.
    pause
    exit /b 1
)

echo.
echo ========================================
echo   ✅ SUCCESS! Pushed to GitHub!
echo ========================================
echo.
echo   🌐 Repository URL:
echo   https://github.com/saynchowdhury/pawdolo
echo.
echo   📊 What was pushed:
echo      • 10 Agent Skills (.pi/skills/)
echo      • Backend code (backend/)
echo      • Frontend config (frontend/)
echo      • Documentation (docs/, *.md)
echo      • Scripts (scripts/)
echo      • Configuration files
echo.
echo   🎯 Next steps:
echo      1. Visit your repository on GitHub
echo      2. Add repository description
echo      3. Add topics: youtube-downloader, instagram, ai-agents
echo      4. Enable GitHub Actions for CI/CD
echo      5. Clone and start developing!
echo.
echo   git clone https://github.com/saynchowdhury/pawdolo.git
echo.

pause
