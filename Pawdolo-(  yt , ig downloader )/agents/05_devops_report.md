# 🔧 DevOps Engineer Report - Sprint 0
**Agent:** @devops  
**Date:** 2026-04-10  
**Status:** 🟡 Setup Phase

---

## 🏗️ Development Environment Setup

### Prerequisites

```bash
# Required
- Node.js >= 18.x
- Python >= 3.10
- Git
- FFmpeg (for video processing)

# Recommended
- VS Code
- Docker Desktop
```

---

## 📁 Project Initialization

### Backend Setup Script

```bash
# scripts/setup_backend.sh
#!/bin/bash

# Create virtual environment
python -m venv venv

# Activate and install dependencies
source venv/bin/activate  # or venv\Scripts\activate on Windows
pip install -r backend/requirements.txt

# Install dev dependencies
pip install pytest pytest-asyncio black flake8 mypy
```

### Frontend Setup Script

```bash
# scripts/setup_frontend.sh
#!/bin/bash

# Install dependencies
cd frontend
npm install

# Install dev dependencies
npm install -D @types/node typescript eslint prettier
```

---

## 🐳 Docker Configuration

### Development Dockerfile

```dockerfile
# docker/Dockerfile.dev
FROM python:3.11-slim

# Install system dependencies
RUN apt-get update && apt-get install -y \
    ffmpeg \
    git \
    curl \
    && rm -rf /var/lib/apt/lists/*

# Install Node.js
RUN curl -fsSL https://deb.nodesource.com/setup_18.x | bash - \
    && apt-get install -y nodejs

WORKDIR /app

# Copy and install Python dependencies
COPY backend/requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copy frontend and install
COPY frontend/package*.json ./frontend/
WORKDIR /app/frontend
RUN npm install

WORKDIR /app

# Expose API port
EXPOSE 8000

CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--reload"]
```

### Production Dockerfile

```dockerfile
# docker/Dockerfile.prod
FROM python:3.11-slim as backend

RUN apt-get update && apt-get install -y ffmpeg \
    && rm -rf /var/lib/apt/lists/*

WORKDIR /app
COPY backend/requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY backend/ ./

FROM node:18-alpine as frontend
WORKDIR /app/frontend
COPY frontend/package*.json ./
RUN npm ci && npm run build

FROM python:3.11-slim
RUN apt-get update && apt-get install -y ffmpeg \
    && rm -rf /var/lib/apt/lists/*

WORKDIR /app
COPY --from=backend /usr/local/lib/python3.11/site-packages /usr/local/lib/python3.11/site-packages
COPY --from=backend /app ./
COPY --from=frontend /app/frontend/dist ./static

CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000"]
```

### Docker Compose

```yaml
# docker-compose.yml
version: '3.8'

services:
  api:
    build:
      context: .
      dockerfile: docker/Dockerfile.dev
    ports:
      - "8000:8000"
    volumes:
      - ./backend:/app
      - downloads:/app/downloads
    environment:
      - DATABASE_URL=sqlite:///./pawdolo.db
      - ENVIRONMENT=development
    command: uvicorn app.main:app --host 0.0.0.0 --reload

  redis:
    image: redis:7-alpine
    ports:
      - "6379:6379"
    volumes:
      - redis_data:/data

volumes:
  downloads:
  redis_data:
```

---

## 🔄 CI/CD Pipeline (GitHub Actions)

### Build & Test Workflow

```yaml
# .github/workflows/ci.yml
name: CI

on:
  push:
    branches: [main, develop]
  pull_request:
    branches: [main]

jobs:
  test-backend:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      
      - name: Setup Python
        uses: actions/setup-python@v5
        with:
          python-version: '3.11'
      
      - name: Install dependencies
        run: |
          pip install -r backend/requirements.txt
          pip install pytest pytest-asyncio pytest-cov
      
      - name: Run tests
        run: pytest backend/tests --cov=backend/app --cov-report=xml
      
      - name: Upload coverage
        uses: codecov/codecov-action@v3
        with:
          files: ./coverage.xml

  test-frontend:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      
      - name: Setup Node.js
        uses: actions/setup-node@v4
        with:
          node-version: '18'
          cache: 'npm'
          cache-dependency-path: frontend/package-lock.json
      
      - name: Install dependencies
        run: cd frontend && npm ci
      
      - name: Run lint
        run: cd frontend && npm run lint
      
      - name: Run tests
        run: cd frontend && npm test
      
      - name: Build
        run: cd frontend && npm run build

  build-desktop:
    needs: [test-backend, test-frontend]
    runs-on: ${{ matrix.os }}
    strategy:
      matrix:
        os: [windows-latest, macos-latest, ubuntu-latest]
    steps:
      - uses: actions/checkout@v4
      
      - name: Setup Node.js
        uses: actions/setup-node@v4
        with:
          node-version: '18'
      
      - name: Install dependencies
        run: cd frontend && npm ci
      
      - name: Build Electron app
        run: cd frontend && npm run build:electron
      
      - name: Upload artifacts
        uses: actions/upload-artifact@v4
        with:
          name: pawdolo-${{ matrix.os }}
          path: frontend/dist/
```

### Release Workflow

```yaml
# .github/workflows/release.yml
name: Release

on:
  push:
    tags:
      - 'v*'

jobs:
  create-release:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      
      - name: Create Release
        id: create_release
        uses: softprops/action-gh-release@v1
        with:
          generate_release_notes: true
          draft: true
```

---

## 📊 Monitoring & Logging

### Logging Configuration

```python
# backend/app/core/logging_config.py
import logging
from pathlib import Path

def setup_logging(log_level: str = "INFO"):
    log_dir = Path("logs")
    log_dir.mkdir(exist_ok=True)
    
    logging.basicConfig(
        level=getattr(logging, log_level.upper()),
        format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
        handlers=[
            logging.FileHandler(log_dir / "pawdolo.log"),
            logging.StreamHandler()
        ]
    )
    
    # Suppress noisy logs
    logging.getLogger("yt_dlp").setLevel(logging.WARNING)
    logging.getLogger("uvicorn.access").setLevel(logging.WARNING)
```

### Health Check Endpoint

```python
# backend/app/api/routes/health.py
from fastapi import APIRouter
from datetime import datetime

router = APIRouter()

@router.get("/health")
async def health_check():
    return {
        "status": "healthy",
        "timestamp": datetime.utcnow().isoformat(),
        "version": "0.1.0"
    }

@router.get("/ready")
async def readiness_check():
    # Check database, external services
    return {"ready": True}
```

---

## 📦 Build Scripts

### Makefile

```makefile
# Makefile
.PHONY: setup dev test build clean

setup:
	python -m venv venv
	. venv/bin/activate && pip install -r backend/requirements.txt
	cd frontend && npm install

dev:
	. venv/bin/activate && uvicorn backend.app.main:app --reload &
	cd frontend && npm run dev

test:
	. venv/bin/activate && pytest backend/tests
	cd frontend && npm test

build:
	cd frontend && npm run build:electron

clean:
	rm -rf venv frontend/node_modules frontend/dist __pycache__
	find . -type d -name "__pycache__" -exec rm -rf {} +
```

---

## 🔐 Environment Configuration

### .env.example

```bash
# .env.example

# Application
APP_NAME=Pawdolo
APP_VERSION=0.1.0
ENVIRONMENT=development

# Backend
DATABASE_URL=sqlite:///./pawdolo.db
LOG_LEVEL=INFO
MAX_CONCURRENT_DOWNLOADS=3

# Frontend
VITE_API_URL=http://localhost:8000

# Download Settings
DEFAULT_DOWNLOAD_PATH=~/Downloads/Pawdolo
DEFAULT_VIDEO_QUALITY=1080p
DEFAULT_FORMAT=mp4
```

---

## 📋 DevOps Checklist

- [ ] Create project repository
- [ ] Setup development environment scripts
- [ ] Configure Docker for development
- [ ] Setup CI/CD pipeline
- [ ] Configure logging
- [ ] Setup monitoring endpoints
- [ ] Create Makefile for common tasks
- [ ] Document setup process
- [ ] Create release workflow
- [ ] Setup automated dependency updates (Dependabot)

---

## 🚀 Deployment Options

### Option 1: Desktop Application (Primary)
- Electron auto-updater
- GitHub Releases for distribution
- Platform-specific installers

### Option 2: Web Application (Future)
- Docker deployment
- Kubernetes for scaling
- CDN for static assets

### Option 3: Hybrid
- Local backend with web frontend
- Tauri for lightweight desktop wrapper

---

*Ready to setup development infrastructure upon team approval*
