# 🚀 Push Pawdolo to GitHub

## Quick Push

### Windows
```bash
scripts\push-to-github.bat
```

### Linux/Mac
```bash
chmod +x scripts/push-to-github.sh
./scripts/push-to-github.sh
```

---

## Manual Steps

If the script doesn't work, follow these manual steps:

### 1. Install Git (if not installed)

**Windows:**
```bash
# Using winget
winget install Git.Git

# Or download from: https://git-scm.com/download/win
```

**Linux:**
```bash
# Ubuntu/Debian
sudo apt install git

# Fedora
sudo dnf install git
```

**Mac:**
```bash
xcode-select --install
```

### 2. Create GitHub Repository

1. Go to: https://github.com/new
2. Repository name: `pawdolo`
3. Owner: `saynchowdhury`
4. Description: "YouTube & Instagram Downloader - 10-Agent Development Team"
5. **Don't** initialize with README (we already have one)
6. Click "Create repository"

### 3. Push to GitHub

```bash
# Initialize git (if not already done)
git init

# Add all files
git add .

# Create initial commit
git commit -m "feat: Initial Pawdolo project setup with 10-agent team

- 10 specialized development agents packaged as skills
- Backend: FastAPI with yt-dlp integration ready
- Frontend: Electron + React + TypeScript setup
- Agent team auto-activation based on prompts
- Complete project scaffolding and documentation

Agents: Product Manager, Technical Architect, Backend Lead, 
Frontend Lead, DevOps Engineer, QA Lead, Security Engineer, 
UI/UX Designer, Data Engineer, Scrum Master"

# Add remote repository
git remote add origin https://github.com/saynchowdhury/pawdolo.git

# Rename branch to main
git branch -M main

# Push to GitHub
git push -u origin main
```

---

## Authentication

### Option 1: Personal Access Token (Recommended)

1. Go to: https://github.com/settings/tokens
2. Click "Generate new token (classic)"
3. Select scopes: `repo`, `workflow`
4. Generate token
5. Copy the token
6. When prompted for password, paste the token

### Option 2: SSH Key

```bash
# Generate SSH key
ssh-keygen -t ed25519 -C "your_email@example.com"

# Add to GitHub
# 1. Copy key: cat ~/.ssh/id_ed25519.pub
# 2. Go to: https://github.com/settings/keys
# 3. Add new SSH key

# Change remote URL to SSH
git remote set-url origin git@github.com:saynchowdhury/pawdolo.git

# Push
git push -u origin main
```

### Option 3: GitHub CLI

```bash
# Install GitHub CLI
# Windows: winget install GitHub.cli
# Mac: brew install gh

# Login
gh auth login

# Push
git push -u origin main
```

---

## Verify Push

After pushing, verify at:
- Repository: https://github.com/saynchowdhury/pawdolo
- Files should be visible
- Commit history should show initial commit

---

## Post-Push Actions

### 1. Add Repository Topics

Go to repository settings and add topics:
- `youtube-downloader`
- `instagram-downloader`
- `electron`
- `fastapi`
- `react`
- `ai-agents`
- `multi-agent-system`

### 2. Enable GitHub Actions

1. Go to Actions tab
2. Enable workflows
3. CI/CD will run automatically on pushes

### 3. Add Environment Variables

In GitHub repository settings:
- Settings → Secrets and variables → Actions
- Add required secrets (if deploying)

### 4. Protect Main Branch

1. Settings → Branches
2. Add branch protection rule for `main`
3. Require pull request reviews

---

## Troubleshooting

### "Repository not found"
```bash
# Make sure repository exists
# Create at: https://github.com/saynchowdhury/pawdolo
```

### "Permission denied"
```bash
# Use Personal Access Token instead of password
# Generate at: https://github.com/settings/tokens
```

### "Large files" error
```bash
# Install Git LFS
git lfs install

# Track large files
git lfs track "*.mp4"
git lfs track "*.zip"

# Re-add files
git add .
git commit -m "fix: Add LFS tracking"
git push
```

---

## Repository URL

**HTTPS:**
```
https://github.com/saynchowdhury/pawdolo.git
```

**SSH:**
```
git@github.com:saynchowdhury/pawdolo.git
```

---

**Ready to push! 🚀**
