"""
Core download logic using yt-dlp.
"""

import os
import shutil
import yt_dlp
from rich.console import Console
from rich.progress import (
    Progress,
    TextColumn,
    BarColumn,
    DownloadColumn,
    TransferSpeedColumn,
    TimeRemainingColumn,
)
from typing import Dict, List, Optional
from .utils import sanitize_filename, get_download_path

console = Console()


def get_ffmpeg_location():
    """
    Get FFmpeg location from PATH.
    
    Returns:
        str or None: Path to ffmpeg executable if found
    """
    ffmpeg_path = shutil.which('ffmpeg')
    if ffmpeg_path:
        # Return the directory containing ffmpeg
        return os.path.dirname(ffmpeg_path)
    return None


class YouTubeDownloader:
    """Handle YouTube video and audio downloads."""
    
    def __init__(self, url: str):
        """
        Initialize the downloader.
        
        Args:
            url: YouTube video URL
        """
        self.url = url
        self.download_path = get_download_path()
        
    def get_available_formats(self) -> Dict[str, List[Dict]]:
        """
        Get available formats for the video.
        
        Returns:
            Dict containing video and audio formats
        """
        ydl_opts = {
            'quiet': True,
            'no_warnings': True,
        }
        
        try:
            with yt_dlp.YoutubeDL(ydl_opts) as ydl:
                info = ydl.extract_info(self.url, download=False)
                
                # Extract video formats
                video_formats = []
                audio_formats = []
                
                for fmt in info.get('formats', []):
                    # Video formats (with both video and audio, or video only)
                    if fmt.get('vcodec') != 'none' and fmt.get('height'):
                        video_formats.append({
                            'format_id': fmt['format_id'],
                            'resolution': f"{fmt['height']}p",
                            'ext': fmt.get('ext', 'mp4'),
                            'filesize': fmt.get('filesize', 0),
                        })
                    
                    # Audio-only formats
                    elif fmt.get('acodec') != 'none' and fmt.get('vcodec') == 'none':
                        audio_formats.append({
                            'format_id': fmt['format_id'],
                            'quality': fmt.get('abr', 'unknown'),
                            'ext': fmt.get('ext', 'mp3'),
                            'filesize': fmt.get('filesize', 0),
                        })
                
                # Sort and deduplicate
                video_formats = self._deduplicate_formats(video_formats, 'resolution')
                audio_formats = self._deduplicate_formats(audio_formats, 'quality')
                
                return {
                    'video': video_formats,
                    'audio': audio_formats,
                    'title': info.get('title', 'video'),
                }
                
        except Exception as e:
            console.print(f"[red]Error fetching formats: {str(e)}[/red]")
            return {'video': [], 'audio': [], 'title': 'video'}
    
    def _deduplicate_formats(self, formats: List[Dict], key: str) -> List[Dict]:
        """
        Remove duplicate formats based on a key.
        
        Args:
            formats: List of format dictionaries
            key: Key to deduplicate on
            
        Returns:
            List of unique formats
        """
        seen = set()
        unique_formats = []
        
        for fmt in formats:
            if fmt[key] not in seen:
                seen.add(fmt[key])
                unique_formats.append(fmt)
        
        return unique_formats
    
    def download_video(self, resolution: str = "best") -> bool:
        """
        Download video with specified resolution.
        
        Args:
            resolution: Desired resolution (e.g., "1080p", "720p", or "best")
            
        Returns:
            bool: True if successful, False otherwise
        """
        # Configure yt-dlp options for video download
        ydl_opts = {
            'format': self._get_video_format_string(resolution),
            'outtmpl': os.path.join(self.download_path, '%(title)s.%(ext)s'),
            'progress_hooks': [self._progress_hook],
            'quiet': True,
            'no_warnings': True,
        }
        
        # Add FFmpeg location if found
        ffmpeg_loc = get_ffmpeg_location()
        if ffmpeg_loc:
            ydl_opts['ffmpeg_location'] = ffmpeg_loc
        
        try:
            with yt_dlp.YoutubeDL(ydl_opts) as ydl:
                console.print(f"[cyan]Downloading video to: {self.download_path}[/cyan]")
                ydl.download([self.url])
                console.print("[green]✓ Download completed successfully![/green]")
                return True
                
        except Exception as e:
            console.print(f"[red]Error downloading video: {str(e)}[/red]")
            return False
    
    def download_audio(self, quality: str = "best") -> bool:
        """
        Download audio only.
        
        Args:
            quality: Audio quality preference
            
        Returns:
            bool: True if successful, False otherwise
        """
        # Configure yt-dlp options for audio download
        ydl_opts = {
            'format': 'bestaudio/best',
            'outtmpl': os.path.join(self.download_path, '%(title)s.%(ext)s'),
            'postprocessors': [{
                'key': 'FFmpegExtractAudio',
                'preferredcodec': 'mp3',
                'preferredquality': '192',
            }],
            'progress_hooks': [self._progress_hook],
            'quiet': True,
            'no_warnings': True,
        }
        
        # Add FFmpeg location if found
        ffmpeg_loc = get_ffmpeg_location()
        if ffmpeg_loc:
            ydl_opts['ffmpeg_location'] = ffmpeg_loc
        
        # Adjust quality if specified
        if quality != "best" and quality.replace('k', '').isdigit():
            ydl_opts['postprocessors'][0]['preferredquality'] = quality.replace('k', '')
        
        try:
            with yt_dlp.YoutubeDL(ydl_opts) as ydl:
                console.print(f"[cyan]Downloading audio to: {self.download_path}[/cyan]")
                ydl.download([self.url])
                console.print("[green]✓ Download completed successfully![/green]")
                return True
                
        except Exception as e:
            console.print(f"[red]Error downloading audio: {str(e)}[/red]")
            return False
    
    def _get_video_format_string(self, resolution: str) -> str:
        """
        Get yt-dlp format string for video download.
        
        Args:
            resolution: Desired resolution
            
        Returns:
            str: Format string for yt-dlp
        """
        if resolution == "best":
            return "bestvideo[ext=mp4]+bestaudio[ext=m4a]/best[ext=mp4]/best"
        else:
            height = resolution.replace('p', '')
            return f"bestvideo[height<={height}][ext=mp4]+bestaudio[ext=m4a]/best[height<={height}][ext=mp4]/best"
    
    def _progress_hook(self, d):
        """
        Progress hook for yt-dlp downloads.
        
        Args:
            d: Download progress dictionary
        """
        if d['status'] == 'downloading':
            # Extract progress information
            downloaded = d.get('downloaded_bytes', 0)
            total = d.get('total_bytes', 0) or d.get('total_bytes_estimate', 0)
            speed = d.get('speed')
            
            if total > 0:
                percent = (downloaded / total) * 100
                # Handle None speed gracefully
                if speed and speed > 0:
                    speed_mb = speed / 1024 / 1024
                    console.print(
                        f"\r[cyan]Progress: {percent:.1f}% "
                        f"({downloaded}/{total} bytes) "
                        f"Speed: {speed_mb:.2f} MB/s[/cyan]",
                        end=""
                    )
                else:
                    console.print(
                        f"\r[cyan]Progress: {percent:.1f}% "
                        f"({downloaded}/{total} bytes)[/cyan]",
                        end=""
                    )
        elif d['status'] == 'finished':
            console.print("\n[green]Download finished, processing...[/green]")
