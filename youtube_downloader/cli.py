"""
Main CLI interface for the YouTube downloader.
"""

import sys
from rich.console import Console
from rich.panel import Panel
from rich.prompt import Prompt, Confirm
from rich import box
import inquirer
from .downloader import YouTubeDownloader
from .utils import validate_youtube_url

console = Console()


def print_banner():
    """Display welcome banner."""
    banner = """
[bold cyan]╔═══════════════════════════════════════════════╗[/bold cyan]
[bold cyan]║                                               ║[/bold cyan]
[bold cyan]║         YouTube Downloader CLI v1.0           ║[/bold cyan]
[bold cyan]║         Download Videos & Audio Easily        ║[/bold cyan]
[bold cyan]║                                               ║[/bold cyan]
[bold cyan]╚═══════════════════════════════════════════════╝[/bold cyan]
    """
    console.print(banner)


def get_youtube_url() -> str:
    """
    Get and validate YouTube URL from user.
    
    Returns:
        str: Valid YouTube URL
    """
    while True:
        console.print("\n[bold yellow]Step 1: Enter YouTube URL[/bold yellow]")
        url = Prompt.ask("[cyan]Paste your YouTube video URL here[/cyan]").strip()
        
        if validate_youtube_url(url):
            console.print("[green]✓ Valid YouTube URL[/green]")
            return url
        else:
            console.print("[red]✗ Invalid YouTube URL. Please try again.[/red]")


def select_download_type() -> str:
    """
    Let user select download type (audio or video).
    
    Returns:
        str: Selected download type ('audio' or 'video')
    """
    console.print("\n[bold yellow]Step 2: Choose Download Type[/bold yellow]")
    
    questions = [
        inquirer.List(
            'download_type',
            message="What would you like to download?",
            choices=[
                ('🎵 Audio Only (MP3)', 'audio'),
                ('🎬 Video with Audio (MP4)', 'video'),
            ],
        ),
    ]
    
    answers = inquirer.prompt(questions)
    return answers['download_type'] if answers else 'video'


def select_video_quality(downloader: YouTubeDownloader) -> str:
    """
    Let user select video quality.
    
    Args:
        downloader: YouTubeDownloader instance
        
    Returns:
        str: Selected resolution
    """
    console.print("\n[bold yellow]Step 3: Choose Video Quality[/bold yellow]")
    
    # Get available formats
    with console.status("[cyan]Fetching available qualities...[/cyan]"):
        formats = downloader.get_available_formats()
    
    video_formats = formats.get('video', [])
    
    if not video_formats:
        console.print("[yellow]Could not fetch specific qualities. Using best available.[/yellow]")
        return "best"
    
    # Create choices from available formats
    choices = [('Best Available Quality', 'best')]
    
    # Add unique resolutions
    resolutions = sorted(
        set(fmt['resolution'] for fmt in video_formats),
        key=lambda x: int(x.replace('p', '')),
        reverse=True
    )
    
    for res in resolutions:
        choices.append((f'{res}', res))
    
    questions = [
        inquirer.List(
            'quality',
            message="Select video quality",
            choices=choices,
        ),
    ]
    
    answers = inquirer.prompt(questions)
    return answers['quality'] if answers else 'best'


def select_audio_quality() -> str:
    """
    Let user select audio quality.
    
    Returns:
        str: Selected audio quality
    """
    console.print("\n[bold yellow]Step 3: Choose Audio Quality[/bold yellow]")
    
    questions = [
        inquirer.List(
            'quality',
            message="Select audio quality",
            choices=[
                ('Best Available Quality', 'best'),
                ('High (320k)', '320k'),
                ('Medium (192k)', '192k'),
                ('Low (128k)', '128k'),
            ],
        ),
    ]
    
    answers = inquirer.prompt(questions)
    return answers['quality'] if answers else 'best'


def main():
    """Main CLI entry point."""
    try:
        # Print banner
        print_banner()
        
        # Step 1: Get YouTube URL
        url = get_youtube_url()
        
        # Create downloader instance
        downloader = YouTubeDownloader(url)
        
        # Step 2: Select download type
        download_type = select_download_type()
        
        # Step 3: Select quality and download
        if download_type == 'audio':
            quality = select_audio_quality()
            console.print(f"\n[bold green]Starting audio download...[/bold green]")
            success = downloader.download_audio(quality)
        else:
            quality = select_video_quality(downloader)
            console.print(f"\n[bold green]Starting video download...[/bold green]")
            success = downloader.download_video(quality)
        
        # Final message
        if success:
            console.print("\n[bold green]━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━[/bold green]")
            console.print("[bold green]     Download Complete! Enjoy! 🎉     [/bold green]")
            console.print("[bold green]━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━[/bold green]\n")
        else:
            console.print("\n[bold red]Download failed. Please try again.[/bold red]\n")
            sys.exit(1)
            
    except KeyboardInterrupt:
        console.print("\n\n[yellow]Download cancelled by user.[/yellow]")
        sys.exit(0)
    except Exception as e:
        console.print(f"\n[red]An error occurred: {str(e)}[/red]")
        sys.exit(1)


if __name__ == "__main__":
    main()
