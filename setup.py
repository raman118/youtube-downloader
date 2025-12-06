"""
Setup configuration for YouTube Downloader CLI.
"""

from setuptools import setup, find_packages
import os

# Read the contents of README file
this_directory = os.path.abspath(os.path.dirname(__file__))
with open(os.path.join(this_directory, 'README.md'), encoding='utf-8') as f:
    long_description = f.read()

# Read requirements
with open(os.path.join(this_directory, 'requirements.txt'), encoding='utf-8') as f:
    requirements = [line.strip() for line in f if line.strip() and not line.startswith('#')]

setup(
    name='youtube-downloader-cli',
    version='1.0.0',
    author='raman118',
    description='A professional CLI tool for downloading YouTube videos and audio',
    long_description=long_description,
    long_description_content_type='text/markdown',
    url='https://github.com/raman118/youtube-downloader',
    packages=find_packages(),
    classifiers=[
        'Development Status :: 5 - Production/Stable',
        'Intended Audience :: End Users/Desktop',
        'Topic :: Multimedia :: Video',
        'License :: OSI Approved :: MIT License',
        'Programming Language :: Python :: 3',
        'Programming Language :: Python :: 3.7',
        'Programming Language :: Python :: 3.8',
        'Programming Language :: Python :: 3.9',
        'Programming Language :: Python :: 3.10',
        'Programming Language :: Python :: 3.11',
    ],
    python_requires='>=3.7',
    install_requires=requirements,
    entry_points={
        'console_scripts': [
            'ytdl=youtube_downloader.cli:main',
            'youtube-downloader=youtube_downloader.cli:main',
        ],
    },
    keywords='youtube downloader video audio cli mp3 mp4',
    project_urls={
        'Bug Reports': 'https://github.com/raman118/youtube-downloader/issues',
        'Source': 'https://github.com/raman118/youtube-downloader',
    },
)
