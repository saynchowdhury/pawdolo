# 🐾 Pawdolo

**YouTube & Instagram Downloader**

A cross-platform desktop application for downloading videos from YouTube and Instagram with support for multiple formats, qualities, and batch downloads.

![Status](https://img.shields.io/badge/status-planning-yellow)
![License](https://img.shields.io/badge/license-MIT-blue)
![Python](https://img.shields.io/badge/python-3.10+-blue)
![Node](https://img.shields.io/badge/node-18+-green)

---

## 📋 Table of Contents

- [Features](#features)
- [Tech Stack](#tech-stack)
- [Team](#team)
- [Getting Started](#getting-started)
- [Project Structure](#project-structure)
- [Development](#development)
- [Contributing](#contributing)
- [License](#license)

---

## ✨ Features

### MVP (Phase 1)
- ✅ YouTube video download
- ✅ Instagram Reels/Posts download
- ✅ Multiple quality options (144p - 4K)
- ✅ Format selection (MP4, WEBM, MP3)
- ✅ Download progress tracking
- ✅ Download history
- ✅ Dark/Light theme

### Phase 2
- ⬜ Playlist/Bulk download
- ⬜ Batch URL processing
- ⬜ Subtitle download
- ⬜ Thumbnail extraction

### Phase 3
- ⬜ Built-in video player
- ⬜ Video conversion tools
- ⬜ Cloud storage integration
- ⬜ Scheduler

---

## 🛠️ Tech Stack

| Layer | Technology |
|-------|------------|
| **Frontend** | Electron + React + TypeScript |
| **Backend** | Python + FastAPI |
| **Download Engine** | yt-dlp |
| **Database** | SQLite (local) |
| **Cache** | Redis (optional) |
| **Styling** | TailwindCSS |
| **State Management** | Zustand |
| **Testing** | pytest + Playwright |

---

## 👥 Development Team

This project uses a specialized 10-agent team structure:

| Role | Responsibility |
|------|----------------|
| Product Manager | Requirements & planning |
| Technical Architect | System design |
| Backend Lead | API & download engine |
| Frontend Lead | UI components |
| DevOps Engineer | CI/CD & deployment |
| QA Lead | Testing strategy |
| Security Engineer | Security audit |
| UI/UX Designer | User experience |
| Data Engineer | Data architecture |
| Scrum Master | Sprint coordination |

### Loading Team Skills

```bash
# Load all team skills
./scripts/load-skills.sh  # Linux/Mac
scripts\load-skills.bat   # Windows

# Use individual skills
/skill:product-manager
/skill:technical-architect
/skill:backend-lead
# ... etc
```

---

## 🚀 Getting Started

### Prerequisites

- Python 3.10+
- Node.js 18+
- Git
- FFmpeg

### Installation

```bash
# Clone the repository
git clone https://github.com/yourusername/pawdolo.git
cd pawdolo

# Setup backend
cd backend
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate
pip install -r requirements.txt

# Setup frontend
cd ../frontend
npm install

# Run development
npm run dev
```

---

## 📁 Project Structure

```
pawdolo/
├── backend/
│   ├── app/
│   │   ├── api/
│   │   ├── core/
│   │   ├── services/
│   │   ├── models/
│   │   └── db/
│   └── tests/
├── frontend/
│   ├── src/
│   │   ├── main/
│   │   ├── renderer/
│   │   └── preload/
│   └── public/
├── .pi/skills/          # Team agent skills
├── agents/              # Agent reports
├── scripts/
├── docker/
├── docs/
└── TEAM_STRUCTURE.md
```

---

## 📖 Development

### Running Tests

```bash
# Backend tests
pytest backend/tests

# Frontend tests
cd frontend && npm test

# E2E tests
npm run test:e2e
```

### Building

```bash
# Build desktop app
npm run build:electron

# Build for specific platform
npm run build:win
npm run build:mac
npm run build:linux
```

---

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Run tests
5. Submit a pull request

---

## 📄 License

MIT License - see [LICENSE](LICENSE) for details.

---

**Built with ❤️ by the Pawdolo Team**
