"""Clean raw VTT subtitle content into plain text."""

import re


def clean_vtt_text(raw_vtt: str) -> str:
    """Parse raw VTT content and return clean, deduplicated transcript text.

    Strips VTT headers, timestamps, positioning metadata, and HTML tags,
    then deduplicates consecutive identical lines (common in auto-generated
    subtitles).

    Args:
        raw_vtt: Full contents of a ``.vtt`` subtitle file.

    Returns:
        Cleaned transcript as a single whitespace-joined string.
    """
    lines = raw_vtt.split("\n")
    text_lines: list[str] = []

    for line in lines:
        line = line.strip()
        if not line:
            continue
        # Skip VTT header and metadata
        if re.match(r"^(WEBVTT|NOTE|Kind:|Language:|align:|position:)", line):
            continue
        # Skip timestamp lines  (e.g. 00:00:01.000 --> 00:00:04.000)
        if re.match(r"^\d{2}:\d{2}", line):
            continue
        # Strip inline HTML tags like <c>, </c>, <b>, etc.
        clean = re.sub(r"<[^>]+>", "", line)
        if clean:
            text_lines.append(clean)

    # Deduplicate consecutive identical lines
    deduped: list[str] = []
    for line in text_lines:
        if not deduped or deduped[-1] != line:
            deduped.append(line)

    return " ".join(deduped)
