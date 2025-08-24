#!/usr/bin/env python3
"""
youtube_downloader_dl.py
Download YouTube videos or audio using yt-dlp.
"""

import argparse
import subprocess

def download_video(url, output=None, audio_only=False):
    cmd = ["yt-dlp"]

    if audio_only:
        cmd += ["-x", "--audio-format", "mp3"]

    if output:
        cmd += ["-o", output]

    cmd.append(url)

    subprocess.run(cmd)

def main():
    parser = argparse.ArgumentParser(description="YouTube Downloader with yt-dlp")
    parser.add_argument("--url", required=True, help="YouTube video URL")
    parser.add_argument("--output", help="Output filename (e.g., myvideo.%(ext)s)")
    parser.add_argument("--audio", action="store_true", help="Download audio only (mp3)")
    args = parser.parse_args()

    download_video(args.url, args.output, args.audio)

if __name__ == "__main__":
    main()
