"""Download and return transcript text from a YouTube video."""

import os
import re
from pathlib import Path

from youtube_transcript_api import YouTubeTranscriptApi

from app.config import TRANSCRIPTS_DIR


def download_subtitles(video_url: str) -> str:
    """Fetch English transcript from a YouTube video.

    Uses youtube-transcript-api which works from cloud servers (no bot detection).
    Results are cached in ``data/transcripts/<video_id>.txt``.

    Args:
        video_url: Full YouTube video URL.

    Returns:
        Plain text transcript (already cleaned, no VTT formatting).

    Raises:
        FileNotFoundError: If no English transcript is available.
    """
    video_id = _extract_video_id(video_url)
    cached = os.path.join(TRANSCRIPTS_DIR, f"{video_id}.txt")

    # Return cached if exists
    if os.path.exists(cached):
        with open(cached, "r", encoding="utf-8") as f:
            return f.read()

    try:
        # Fetch transcript — tries manual then auto-generated English
        ytt_api = YouTubeTranscriptApi()
        entries = ytt_api.fetch(video_id, languages=["en"])
        text = " ".join(entry.text for entry in entries)

    except Exception as e:
        raise FileNotFoundError(f"No English transcript available for this video: {e}")

    # Cache for future use
    os.makedirs(TRANSCRIPTS_DIR, exist_ok=True)
    with open(cached, "w", encoding="utf-8") as f:
        f.write(text)

    return text


def _extract_video_id(url: str) -> str:
    """Best-effort extraction of the 11-char YouTube video ID."""
    match = re.search(r"(?:v=|/)([0-9A-Za-z_-]{11})", url)
    return match.group(1) if match else "unknown"
