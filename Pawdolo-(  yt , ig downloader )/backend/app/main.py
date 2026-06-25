from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from contextlib import asynccontextmanager
import logging

from app.config import settings
from app.core.logging_config import setup_logging
from app.core.agent_team import team as agent_team
from app.api.routes import download, history, settings as settings_routes, health
from app.db.database import init_db

# Setup logging
setup_logging(settings.LOG_LEVEL)
logger = logging.getLogger(__name__)


@asynccontextmanager
async def lifespan(app: FastAPI):
    """Application lifespan events"""
    # Startup
    logger.info("Starting Pawdolo API...")
    logger.info(f"Loading Agent Team from: {agent_team.skills_path}")
    logger.info(f"Loaded {len(agent_team.agent_skills)} agent skills")
    await init_db()
    logger.info("Database initialized")
    logger.info("🚀 Pawdolo API ready with Agent Team!")
    yield
    # Shutdown
    logger.info("Shutting down Pawdolo API...")


app = FastAPI(
    title=settings.APP_NAME,
    version=settings.APP_VERSION,
    description="YouTube & Instagram Downloader API",
    lifespan=lifespan,
)

# CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.CORS_ORIGINS.split(","),
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Include routers
app.include_router(download.router, prefix="/api/v1/download", tags=["download"])
app.include_router(history.router, prefix="/api/v1/history", tags=["history"])
app.include_router(settings_routes.router, prefix="/api/v1/settings", tags=["settings"])
app.include_router(health.router, tags=["health"])


@app.get("/")
async def root():
    return {
        "name": settings.APP_NAME,
        "version": settings.APP_VERSION,
        "status": "running",
        "agents_loaded": len(agent_team.agent_skills),
        "active_agents": agent_team.active_agents
    }


@app.get("/agents")
async def list_agents():
    """List all available agents"""
    return {
        "total_agents": len(agent_team.AGENT_TRIGGERS),
        "agents": list(agent_team.AGENT_TRIGGERS.keys()),
        "active": agent_team.active_agents
    }


@app.post("/agents/activate")
async def activate_agents(prompt: dict):
    """Activate agents based on prompt"""
    prompt_text = prompt.get("prompt", "")
    activated = agent_team.activate(prompt_text)
    return {
        "prompt": prompt_text,
        "activated_agents": activated,
        "count": len(activated)
    }
