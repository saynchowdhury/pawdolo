from fastapi import APIRouter
from pydantic import BaseModel
from typing import Optional

router = APIRouter()


class AppSettings(BaseModel):
    download_path: str = "~/Downloads/Pawdolo"
    default_quality: str = "1080p"
    default_format: str = "mp4"
    max_concurrent_downloads: int = 3
    theme: str = "dark"
    notifications_enabled: bool = True
    auto_update: bool = True


# In-memory settings (will be replaced with database)
current_settings = AppSettings()


@router.get("/", response_model=AppSettings)
async def get_settings():
    """Get current application settings"""
    return current_settings


@router.put("/", response_model=AppSettings)
async def update_settings(settings: AppSettings):
    """Update application settings"""
    global current_settings
    current_settings = settings
    return current_settings
