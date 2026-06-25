from enum import Enum


class Platform(Enum):
    """Supported download platforms"""
    YOUTUBE = "youtube"
    INSTAGRAM = "instagram"
    UNKNOWN = "unknown"


class DownloadStatus(Enum):
    """Download status enumeration"""
    PENDING = "pending"
    DOWNLOADING = "downloading"
    PROCESSING = "processing"
    COMPLETED = "completed"
    FAILED = "failed"
    CANCELLED = "cancelled"


class VideoQuality(Enum):
    """Video quality options"""
    P2160 = "2160p"  # 4K
    P1440 = "1440p"  # 2K
    P1080 = "1080p"
    P720 = "720p"
    P480 = "480p"
    P360 = "360p"
    P144 = "144p"
    BEST = "best"
    WORST = "worst"


class VideoFormat(Enum):
    """Video format options"""
    MP4 = "mp4"
    WEBM = "webm"
    MKV = "mkv"


class AudioFormat(Enum):
    """Audio format options"""
    MP3 = "mp3"
    M4A = "m4a"
    WAV = "wav"
    BEST = "best"
