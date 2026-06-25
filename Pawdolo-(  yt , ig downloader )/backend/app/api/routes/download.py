from fastapi import APIRouter, HTTPException, BackgroundTasks
from pydantic import BaseModel
from typing import Optional, List
import uuid
from datetime import datetime

from app.core.extractor import URLExtractor
from app.core.enums import Platform, DownloadStatus

router = APIRouter()

# In-memory download tracking (will be replaced with database)
active_downloads = {}


class DownloadInfoRequest(BaseModel):
    url: str


class DownloadInfoResponse(BaseModel):
    id: str
    url: str
    title: str
    platform: str
    duration: Optional[int] = None
    thumbnail: Optional[str] = None
    available_qualities: List[str]


class DownloadStartRequest(BaseModel):
    url: str
    quality: str = "1080p"
    format: str = "mp4"


class DownloadStartResponse(BaseModel):
    download_id: str
    status: str
    message: str


class DownloadStatusResponse(BaseModel):
    download_id: str
    status: str
    progress: float
    title: Optional[str] = None
    eta: Optional[str] = None
    speed: Optional[str] = None


@router.post("/info", response_model=DownloadInfoResponse)
async def get_video_info(request: DownloadInfoRequest):
    """Get video information without downloading"""
    
    # Validate URL
    if not URLExtractor.is_valid(request.url):
        raise HTTPException(status_code=400, detail="Unsupported or invalid URL")
    
    platform = URLExtractor.extract_platform(request.url)
    
    # TODO: Implement actual yt-dlp info extraction
    # This is a placeholder response
    return DownloadInfoResponse(
        id=str(uuid.uuid4()),
        url=request.url,
        title="Video Title (Placeholder)",
        platform=platform.value,
        duration=180,
        thumbnail="https://via.placeholder.com/1280x720",
        available_qualities=["2160p", "1440p", "1080p", "720p", "480p", "360p"]
    )


@router.post("/start", response_model=DownloadStartResponse)
async def start_download(
    request: DownloadStartRequest,
    background_tasks: BackgroundTasks
):
    """Start a new download"""
    
    # Validate URL
    if not URLExtractor.is_valid(request.url):
        raise HTTPException(status_code=400, detail="Unsupported or invalid URL")
    
    download_id = str(uuid.uuid4())
    
    # Track download
    active_downloads[download_id] = {
        "id": download_id,
        "url": request.url,
        "quality": request.quality,
        "format": request.format,
        "status": DownloadStatus.PENDING.value,
        "progress": 0.0,
        "created_at": datetime.utcnow(),
    }
    
    # TODO: Add actual download task to background
    # background_tasks.add_task(download_video, download_id, request.url, request.quality, request.format)
    
    return DownloadStartResponse(
        download_id=download_id,
        status="pending",
        message="Download started"
    )


@router.get("/status/{download_id}", response_model=DownloadStatusResponse)
async def get_download_status(download_id: str):
    """Get download status"""
    
    if download_id not in active_downloads:
        raise HTTPException(status_code=404, detail="Download not found")
    
    download = active_downloads[download_id]
    
    return DownloadStatusResponse(
        download_id=download_id,
        status=download["status"],
        progress=download["progress"],
        title="Video Title",
        eta="00:30",
        speed="2.5 MB/s"
    )


@router.post("/cancel/{download_id}")
async def cancel_download(download_id: str):
    """Cancel an active download"""
    
    if download_id not in active_downloads:
        raise HTTPException(status_code=404, detail="Download not found")
    
    # TODO: Implement actual cancellation
    active_downloads[download_id]["status"] = DownloadStatus.CANCELLED.value
    
    return {
        "download_id": download_id,
        "status": "cancelled",
        "message": "Download cancelled successfully"
    }
