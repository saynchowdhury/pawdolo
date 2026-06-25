# ⚙️ Backend Lead Report - Sprint 0
**Agent:** @backend_lead  
**Date:** 2026-04-10  
**Status:** 🟡 Research Phase

---

## 🔍 Download Engine Research

### Primary Library: yt-dlp

**Why yt-dlp over youtube-dl?**
- ✅ Active maintenance (youtube-dl is largely unmaintained)
- ✅ Better performance and speed
- ✅ More site support (1000+ sites including YT & IG)
- ✅ Better error handling
- ✅ Regular updates for platform changes
- ✅ Built-in rate limiting handling

**Installation:**
```bash
pip install yt-dlp
```

---

## 📝 Core Implementation Plan

### 1. URL Extractor Service

```python
# core/extractor.py
from enum import Enum
import re

class Platform(Enum):
    YOUTUBE = "youtube"
    INSTAGRAM = "instagram"
    UNKNOWN = "unknown"

class URLExtractor:
    YOUTUBE_PATTERNS = [
        r'(?:https?:\/\/)?(?:www\.)?(?:youtube\.com\/(?:[^\/\n\s]+\/\S+\/|(?:v|e(?:mbed)?)\/|\S*?[?&]v=)|youtu\.be\/)([a-zA-Z0-9_-]{11})',
        r'(?:https?:\/\/)?(?:www\.)?youtube\.com\/playlist\?list=([a-zA-Z0-9_-]+)',
    ]
    
    INSTAGRAM_PATTERNS = [
        r'(?:https?:\/\/)?(?:www\.)?instagram\.com\/reel\/([a-zA-Z0-9_-]+)',
        r'(?:https?:\/\/)?(?:www\.)?instagram\.com\/p\/([a-zA-Z0-9_-]+)',
        r'(?:https?:\/\/)?(?:www\.)?instagram\.com\/stories\/([^\/]+)\/([0-9]+)',
    ]
    
    @classmethod
    def extract_platform(cls, url: str) -> Platform:
        # Implementation here
        pass
    
    @classmethod
    def extract_video_id(cls, url: str) -> str:
        # Implementation here
        pass
```

### 2. Download Manager Service

```python
# services/download_service.py
import yt_dlp
from typing import Dict, Optional, Callable
import asyncio

class DownloadManager:
    def __init__(self):
        self.active_downloads: Dict[str, DownloadSession] = {}
        self.max_concurrent = 3
    
    async def get_video_info(self, url: str) -> dict:
        """Extract video information without downloading"""
        ydl_opts = {
            'quiet': True,
            'no_warnings': True,
            'extract_flat': False,
        }
        
        with yt_dlp.YoutubeDL(ydl_opts) as ydl:
            info = ydl.extract_info(url, download=False)
            return self._format_info(info)
    
    async def start_download(
        self,
        url: str,
        output_path: str,
        quality: str = 'best',
        format: str = 'mp4',
        progress_callback: Optional[Callable] = None
    ) -> str:
        """Start download and return download ID"""
        # Implementation here
        pass
    
    async def cancel_download(self, download_id: str) -> bool:
        """Cancel an active download"""
        # Implementation here
        pass
    
    def _format_info(self, info: dict) -> dict:
        """Format yt-dlp info to our standard format"""
        return {
            'id': info.get('id'),
            'title': info.get('title'),
            'duration': info.get('duration'),
            'thumbnail': info.get('thumbnail'),
            'platform': self._detect_platform(info.get('extractor')),
            'formats': self._extract_formats(info.get('formats', [])),
        }
```

### 3. Progress Tracking

```python
# core/progress.py
from dataclasses import dataclass
from enum import Enum
from typing import Optional

class DownloadStatus(Enum):
    PENDING = "pending"
    DOWNLOADING = "downloading"
    PROCESSING = "processing"
    COMPLETED = "completed"
    FAILED = "failed"
    CANCELLED = "cancelled"

@dataclass
class DownloadProgress:
    download_id: str
    status: DownloadStatus
    progress: float  # 0.0 to 100.0
    speed: Optional[float]  # bytes/sec
    eta: Optional[int]  # seconds
    downloaded_bytes: Optional[int]
    total_bytes: Optional[int]
    error_message: Optional[str] = None

class ProgressHook:
    """yt-dlp progress hook"""
    
    def __init__(self, download_id: str, callback: Callable):
        self.download_id = download_id
        self.callback = callback
    
    def __call__(self, d: dict):
        if d['status'] == 'downloading':
            progress = DownloadProgress(
                download_id=self.download_id,
                status=DownloadStatus.DOWNLOADING,
                progress=float(d.get('_percent_str', '0%').strip('%')),
                speed=d.get('_speed_str'),
                eta=d.get('_eta_str'),
                downloaded_bytes=d.get('downloaded_bytes'),
                total_bytes=d.get('total_bytes'),
            )
            self.callback(progress)
        
        elif d['status'] == 'finished':
            progress = DownloadProgress(
                download_id=self.download_id,
                status=DownloadStatus.PROCESSING,
                progress=100.0,
                speed=None,
                eta=0,
                downloaded_bytes=d.get('total_bytes'),
                total_bytes=d.get('total_bytes'),
            )
            self.callback(progress)
```

### 4. Format Options

```python
# config/formats.py
FORMAT_PRESETS = {
    'youtube': {
        'video': {
            'best': {'format': 'bestvideo+bestaudio', 'ext': 'mp4'},
            '1080p': {'format': 'bestvideo[height<=1080]+bestaudio', 'ext': 'mp4'},
            '720p': {'format': 'bestvideo[height<=720]+bestaudio', 'ext': 'mp4'},
            '480p': {'format': 'bestvideo[height<=480]+bestaudio', 'ext': 'mp4'},
            '360p': {'format': 'bestvideo[height<=360]+bestaudio', 'ext': 'mp4'},
        },
        'audio': {
            'best': {'format': 'bestaudio', 'ext': 'mp3'},
            '128kbps': {'format': 'bestaudio', 'ext': 'mp3', 'audio_quality': 5},
            '320kbps': {'format': 'bestaudio', 'ext': 'mp3', 'audio_quality': 0},
        }
    },
    'instagram': {
        'video': {
            'best': {'format': 'best', 'ext': 'mp4'},
        }
    }
}
```

---

## 🧪 Testing Strategy

### Unit Tests
```python
# tests/test_extractor.py
def test_youtube_url_extraction():
    url = "https://www.youtube.com/watch?v=dQw4w9WgXcQ"
    assert URLExtractor.extract_platform(url) == Platform.YOUTUBE
    assert URLExtractor.extract_video_id(url) == "dQw4w9WgXcQ"

def test_instagram_reel_extraction():
    url = "https://www.instagram.com/reel/ABC123xyz/"
    assert URLExtractor.extract_platform(url) == Platform.INSTAGRAM
```

### Integration Tests
```python
# tests/test_download.py
@pytest.mark.asyncio
async def test_get_video_info():
    manager = DownloadManager()
    info = await manager.get_video_info("https://www.youtube.com/watch?v=test")
    assert 'title' in info
    assert 'formats' in info
```

---

## ⚠️ Known Challenges & Solutions

| Challenge | Solution |
|-----------|----------|
| Platform API changes | Regular yt-dlp updates, version pinning |
| Rate limiting | Built-in retries, exponential backoff |
| Geo-blocked content | User notification, proxy support (future) |
| Large file downloads | Stream writing, chunk-based |
| Concurrent downloads | Queue management, max limit |
| FFmpeg dependency | Bundle with app, auto-detect |

---

## 📦 Dependencies

```txt
# requirements.txt
yt-dlp>=2024.0.0
fastapi>=0.109.0
uvicorn>=0.27.0
pydantic>=2.0.0
aiosqlite>=0.19.0
python-multipart>=0.0.6
```

---

## 📋 Implementation Checklist

- [ ] Setup Python project structure
- [ ] Implement URL extractor
- [ ] Create download manager
- [ ] Add progress tracking
- [ ] Implement format selection
- [ ] Create API endpoints
- [ ] Add error handling
- [ ] Write unit tests
- [ ] Write integration tests
- [ ] Document API

---

*Ready to begin implementation upon architecture approval*
