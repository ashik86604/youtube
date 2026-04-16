"""Core utilities and helpers."""

import uuid
from datetime import datetime
from django.utils import timezone


def generate_slug(text):
    """Generate URL-friendly slug from text."""
    from django.utils.text import slugify
    return slugify(text)


def get_file_extension(filename):
    """Get file extension from filename."""
    return filename.split('.')[-1].lower() if '.' in filename else ''


def is_valid_video_file(filename):
    """Check if file is a valid video format."""
    valid_formats = {'mp4', 'mov', 'avi', 'mkv', 'flv', 'webm'}
    return get_file_extension(filename) in valid_formats


def is_valid_image_file(filename):
    """Check if file is a valid image format."""
    valid_formats = {'jpg', 'jpeg', 'png', 'gif', 'webp'}
    return get_file_extension(filename) in valid_formats


def get_video_duration(file_path):
    """Get video duration in seconds (placeholder)."""
    # In production, use ffmpeg or similar library
    return 0


def generate_thumbnail(video_path):
    """Generate thumbnail from video (placeholder)."""
    # In production, use ffmpeg to extract frame
    return None


def calculate_video_quality(file_size, duration):
    """Determine video quality based on file size and duration."""
    if not duration:
        return '720p'
    
    bitrate = (file_size * 8) / (duration * 1000)  # kbps
    
    if bitrate > 5000:
        return '4K'
    elif bitrate > 3500:
        return '1080p'
    elif bitrate > 2000:
        return '720p'
    elif bitrate > 1000:
        return '480p'
    else:
        return '360p'


def format_view_count(views):
    """Format view count for display."""
    if views >= 1_000_000:
        return f"{views / 1_000_000:.1f}M"
    elif views >= 1_000:
        return f"{views / 1_000:.1f}K"
    return str(views)


def format_duration(seconds):
    """Format seconds to readable duration."""
    hours = seconds // 3600
    minutes = (seconds % 3600) // 60
    secs = seconds % 60
    
    if hours:
        return f"{hours}:{minutes:02d}:{secs:02d}"
    return f"{minutes}:{secs:02d}"


def get_time_ago(dt):
    """Get human-readable time difference."""
    if isinstance(dt, datetime):
        now = timezone.now()
    else:
        now = timezone.now()
    
    diff = now - dt
    seconds = diff.total_seconds()
    
    if seconds < 60:
        return "just now"
    elif seconds < 3600:
        return f"{int(seconds // 60)}m ago"
    elif seconds < 86400:
        return f"{int(seconds // 3600)}h ago"
    elif seconds < 604800:
        return f"{int(seconds // 86400)}d ago"
    elif seconds < 2592000:
        return f"{int(seconds // 604800)}w ago"
    elif seconds < 31536000:
        return f"{int(seconds // 2592000)}mo ago"
    else:
        return f"{int(seconds // 31536000)}y ago"
