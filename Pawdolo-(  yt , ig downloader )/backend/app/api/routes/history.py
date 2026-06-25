from fastapi import APIRouter, Depends
from typing import List
from datetime import datetime

router = APIRouter()


# Mock history data
download_history = [
    {
        "id": "1",
        "title": "Sample Video 1",
        "url": "https://youtube.com/watch?v=sample1",
        "platform": "youtube",
        "quality": "1080p",
        "format": "mp4",
        "file_size": 52428800,
        "status": "completed",
        "created_at": "2026-04-09T10:00:00Z",
        "file_path": "~/Downloads/Pawdolo/sample1.mp4"
    }
]


@router.get("/")
async def get_history(limit: int = 50, offset: int = 0):
    """Get download history"""
    return download_history[offset:offset + limit]


@router.get("/{download_id}")
async def get_download_history_item(download_id: str):
    """Get specific download history item"""
    for item in download_history:
        if item["id"] == download_id:
            return item
    
    from fastapi import HTTPException
    raise HTTPException(status_code=404, detail="History item not found")


@router.delete("/{download_id}")
async def delete_history_item(download_id: str):
    """Delete a history item"""
    global download_history
    download_history = [item for item in download_history if item["id"] != download_id]
    
    return {"message": "History item deleted", "id": download_id}


@router.delete("/")
async def clear_history():
    """Clear all download history"""
    global download_history
    download_history = []
    
    return {"message": "History cleared"}
