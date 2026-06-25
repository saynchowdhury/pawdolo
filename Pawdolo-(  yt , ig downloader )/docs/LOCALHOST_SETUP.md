# 🚀 Pawdolo Localhost Setup Guide

## Quick Start

### Windows

```bash
# One-command start
scripts\start-dev.bat
```

### Linux/Mac

```bash
# Make executable
chmod +x scripts/start-dev.sh

# Start servers
./scripts/start-dev.sh
```

---

## Manual Setup

### 1. Backend Setup

```bash
cd backend

# Create virtual environment
python -m venv venv

# Activate virtual environment
# Windows:
venv\Scripts\activate
# Linux/Mac:
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt

# Start server
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

**Backend URLs:**
- API: http://localhost:8000
- API Docs: http://localhost:8000/docs
- Health Check: http://localhost:8000/health

### 2. Frontend Setup

```bash
cd frontend

# Install dependencies
npm install

# Start development server
npm run dev
```

**Frontend URL:**
- App: http://localhost:5173

---

## Agent Team Integration

The Pawdolo Agent Team is automatically loaded when the backend starts.

### Agent Activation

Agents are automatically activated based on keywords in your prompts:

| Agent | Trigger Keywords |
|-------|------------------|
| product-manager | requirements, user stories, planning, features |
| technical-architect | architecture, design, tech stack, system |
| backend-lead | api, backend, database, fastapi, download |
| frontend-lead | ui, frontend, react, component, electron |
| devops-engineer | deploy, docker, ci/cd, pipeline |
| qa-lead | test, qa, quality, pytest, automation |
| security-engineer | security, vulnerability, audit, encryption |
| ui-ux-designer | design, ui, ux, wireframe, prototype |
| data-engineer | data, database, cache, redis, analytics |
| scrum-master | sprint, standup, blocker, retrospective |

### API Endpoints for Agents

```bash
# List all agents
curl http://localhost:8000/agents

# Activate agents based on prompt
curl -X POST http://localhost:8000/agents/activate \
  -H "Content-Type: application/json" \
  -d '{"prompt": "Create a new download endpoint"}'

# Check active agents
curl http://localhost:8000/
```

### Using Agent Skills

```bash
# In pi coding agent, use:
/skill:product-manager
/skill:backend-lead
/skill:frontend-lead
# etc...
```

---

## Testing the Setup

### 1. Test Backend

```bash
# Health check
curl http://localhost:8000/health

# Root endpoint
curl http://localhost:8000/

# List agents
curl http://localhost:8000/agents
```

### 2. Test Download API

```bash
# Get video info (placeholder)
curl -X POST http://localhost:8000/api/v1/download/info \
  -H "Content-Type: application/json" \
  -d '{"url": "https://www.youtube.com/watch?v=dQw4w9WgXcQ"}'

# Start download (placeholder)
curl -X POST http://localhost:8000/api/v1/download/start \
  -H "Content-Type: application/json" \
  -d '{"url": "https://www.youtube.com/watch?v=test", "quality": "1080p"}'
```

### 3. Test Agent Activation

```bash
# Activate backend agent
curl -X POST http://localhost:8000/agents/activate \
  -H "Content-Type: application/json" \
  -d '{"prompt": "I need to create a new API endpoint for downloads"}'

# Response will show activated agents
```

---

## Environment Variables

Copy `.env.example` to `.env` and configure:

```bash
# Backend
DATABASE_URL=sqlite:///./pawdolo.db
LOG_LEVEL=INFO
MAX_CONCURRENT_DOWNLOADS=3

# API
API_HOST=127.0.0.1
API_PORT=8000
CORS_ORIGINS=http://localhost:5173
```

---

## Troubleshooting

### Backend won't start

```bash
# Check Python version
python --version  # Should be 3.10+

# Reinstall dependencies
pip install -r requirements.txt --force-reinstall

# Check port 8000 is free
# Windows:
netstat -ano | findstr :8000
# Linux/Mac:
lsof -i :8000
```

### Frontend won't start

```bash
# Check Node.js version
node --version  # Should be 18+

# Clear node_modules and reinstall
rm -rf node_modules package-lock.json
npm install
```

### Agents not loading

```bash
# Check skills directory
ls .pi/skills/

# Verify skill files exist
ls .pi/skills/backend-lead/SKILL.md
```

---

## Development Workflow

1. **Start servers** using `start-dev.bat` or `start-dev.sh`
2. **Make changes** to backend or frontend code
3. **Hot reload** automatically updates running servers
4. **Test API** at http://localhost:8000/docs
5. **Test UI** at http://localhost:5173
6. **Use agents** via `/skill:<name>` commands

---

## Next Steps

1. ✅ Backend running on localhost:8000
2. ✅ Frontend running on localhost:5173
3. ✅ Agent Team loaded and ready
4. ⬜ Implement yt-dlp download logic
5. ⬜ Build React components
6. ⬜ Connect frontend to backend

---

**Happy Coding! 🎉**
