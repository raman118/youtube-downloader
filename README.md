# YouTube Downloader CLI

A professional command-line tool for downloading YouTube videos and audio with quality selection, built with Python and yt-dlp.

## Features

- Download YouTube videos in multiple resolutions (144p to 4K+)
- Extract audio-only in MP3 format with customizable quality
- Interactive CLI with rich formatting and progress tracking
- Smart format selection with automatic fallback
- FFmpeg integration for audio/video processing
- Cross-platform support (Windows, macOS, Linux)
- Customizable download directory
- Clean and intuitive interface

## Prerequisites

Before installation, ensure you have the following installed:

- **Python 3.7 or higher**
- **FFmpeg** (required for audio extraction and video merging)

### Installing FFmpeg

#### Windows
```bash
# Using Chocolatey
choco install ffmpeg

# Or download from: https://ffmpeg.org/download.html
```

#### macOS
```bash
brew install ffmpeg
```

#### Linux (Ubuntu/Debian)
```bash
sudo apt update
sudo apt install ffmpeg
```

## Installation

### Method 1: Install from GitHub (Recommended)

```bash
# Clone the repository
git clone https://github.com/raman118/youtube-downloader.git
cd youtube-downloader

# Install the package
pip install -e .
```

After installation, you can use the tool with either command:
```bash
ytdl
# or
youtube-downloader
```

### Method 2: Run without installation

```bash
# Clone the repository
git clone https://github.com/raman118/youtube-downloader.git
cd youtube-downloader

# Install dependencies
pip install -r requirements.txt

# Run directly
python -m youtube_downloader.cli
```

### Method 3: Windows Quick Start

For Windows users, simply double-click `run.bat` after installing dependencies.

## Usage

### Basic Usage

Start the interactive CLI:
```bash
ytdl
```

You will be prompted to:
1. Enter a YouTube URL
2. Choose download type (video or audio)
3. Select quality/resolution
4. Confirm download location

### Command Flow Example

```
Welcome to YouTube Downloader CLI
================================

Enter YouTube URL: https://www.youtube.com/watch?v=example
Fetching available formats...

Select download type:
  > Video
    Audio Only

Select video quality:
  > Best Quality
    1080p
    720p
    480p
    360p

Download location: C:\Users\YourName\Downloads
Proceed with download? (Y/n): y

Downloading video to: C:\Users\YourName\Downloads
Progress: 100.0% (50.2MB/50.2MB) Speed: 5.23 MB/s
Download finished, processing...
Download completed successfully!
```

## Project Structure

```
youtube-downloader/
├── youtube_downloader/
│   ├── __init__.py          # Package initialization
│   ├── cli.py               # Interactive command-line interface
│   ├── downloader.py        # Core download logic with yt-dlp
│   └── utils.py             # Utility functions
├── requirements.txt         # Python dependencies
├── setup.py                 # Package configuration
├── LICENSE                  # MIT License
├── README.md               # This file
└── run.bat                 # Windows quick start script
```

## Dependencies

- **yt-dlp** (>=2023.12.30) - Modern YouTube downloader
- **rich** (>=13.7.0) - Rich text formatting and progress bars
- **inquirer** (>=3.2.0) - Interactive CLI prompts

## Features in Detail

### Video Download
- Automatic format selection for best quality
- Support for resolutions from 144p to 4K and beyond
- MP4 format preference with automatic fallback
- Merges best video and audio streams using FFmpeg

### Audio Download
- Extracts high-quality audio from videos
- Converts to MP3 format (192 kbps default)
- Supports custom bitrate selection
- Preserves metadata when available

### Progress Tracking
- Real-time download progress with percentage
- Download speed monitoring (MB/s)
- Estimated time remaining
- Visual progress indicators
- Status updates for post-processing

### User Experience
- Interactive menu-driven interface
- Input validation and error handling
- Clear status messages and confirmations
- Customizable download directory
- Automatic filename sanitization

## Configuration

### Download Location

By default, files are downloaded to your system's Downloads folder:
- **Windows**: `C:\Users\YourName\Downloads`
- **macOS**: `/Users/YourName/Downloads`
- **Linux**: `/home/YourName/Downloads`

The CLI will prompt you to confirm or change the location before each download.

### Custom Download Path

You can modify the default path by editing the `get_download_path()` function in `youtube_downloader/utils.py`.

## Troubleshooting

### FFmpeg Not Found
If you encounter FFmpeg-related errors:
1. Verify FFmpeg is installed: `ffmpeg -version`
2. Ensure FFmpeg is in your system PATH
3. Restart your terminal after installation

### Download Errors
- **Age-restricted videos**: May require authentication (not currently supported)
- **Private videos**: Cannot be downloaded without access
- **Geo-restricted content**: May need VPN or proxy

### Performance Issues
- Slow downloads are typically network-related
- Try selecting a lower quality option
- Check your internet connection speed

## Development

### Running Tests
```bash
# Install development dependencies
pip install -e .[dev]

# Run tests
pytest
```

### Contributing
Contributions are welcome! Please feel free to submit a Pull Request.

1. Fork the repository
2. Create your feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

## License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## Acknowledgments

- Built with [yt-dlp](https://github.com/yt-dlp/yt-dlp), a powerful YouTube downloader
- Uses [rich](https://github.com/Textualize/rich) for beautiful terminal formatting
- Interactive prompts powered by [inquirer](https://github.com/magmax/python-inquirer)

## Disclaimer

This tool is for personal use only. Please respect YouTube's Terms of Service and copyright laws. Only download videos you have permission to download.

## Support

For bugs and feature requests, please [open an issue](https://github.com/raman118/youtube-downloader/issues) on GitHub.

## Roadmap

- [ ] Playlist download support
- [ ] Resume interrupted downloads
- [ ] Download history tracking
- [ ] Concurrent downloads
- [ ] Custom output filename templates
- [ ] Subtitle download support
- [ ] Configuration file support

---

Made with care by [raman118](https://github.com/raman118)
