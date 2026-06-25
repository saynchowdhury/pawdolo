import re
from typing import Optional, Tuple
from app.core.enums import Platform


class URLExtractor:
    """Extract and validate URLs from various platforms"""
    
    YOUTUBE_PATTERNS = [
        # Standard watch URL
        r'(?:https?:\/\/)?(?:www\.)?(?:youtube\.com\/(?:[^\/\n\s]+\/\S+\/|(?:v|e(?:mbed)?)\/|\S*?[?&]v=)|youtu\.be\/)([a-zA-Z0-9_-]{11})',
        # Shorts
        r'(?:https?:\/\/)?(?:www\.)?youtube\.com\/shorts\/([a-zA-Z0-9_-]{11})',
        # Playlist
        r'(?:https?:\/\/)?(?:www\.)?youtube\.com\/playlist\?list=([a-zA-Z0-9_-]+)',
    ]
    
    INSTAGRAM_PATTERNS = [
        # Reels
        r'(?:https?:\/\/)?(?:www\.)?instagram\.com\/reel\/([a-zA-Z0-9_-]+)',
        # Posts
        r'(?:https?:\/\/)?(?:www\.)?instagram\.com\/p\/([a-zA-Z0-9_-]+)',
        # TV/IGTV
        r'(?:https?:\/\/)?(?:www\.)?instagram\.com\/tv\/([a-zA-Z0-9_-]+)',
    ]
    
    @classmethod
    def extract_platform(cls, url: str) -> Platform:
        """Detect platform from URL"""
        url = url.strip()
        
        for pattern in cls.YOUTUBE_PATTERNS:
            if re.search(pattern, url):
                return Platform.YOUTUBE
        
        for pattern in cls.INSTAGRAM_PATTERNS:
            if re.search(pattern, url):
                return Platform.INSTAGRAM
        
        return Platform.UNKNOWN
    
    @classmethod
    def extract_video_id(cls, url: str) -> Optional[str]:
        """Extract video ID from URL"""
        url = url.strip()
        
        # Try YouTube patterns
        for pattern in cls.YOUTUBE_PATTERNS:
            match = re.search(pattern, url)
            if match:
                return match.group(1)
        
        # Try Instagram patterns
        for pattern in cls.INSTAGRAM_PATTERNS:
            match = re.search(pattern, url)
            if match:
                return match.group(1)
        
        return None
    
    @classmethod
    def is_valid(cls, url: str) -> bool:
        """Validate if URL is from supported platform"""
        return cls.extract_platform(url) != Platform.UNKNOWN
    
    @classmethod
    def normalize(cls, url: str) -> str:
        """Normalize URL to standard format"""
        url = url.strip()
        
        # Add https if missing
        if not url.startswith(('http://', 'https://')):
            url = f'https://{url}'
        
        return url
