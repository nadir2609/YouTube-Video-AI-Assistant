"""General-purpose helper utilities."""

from __future__ import annotations


def truncate(text: str, max_chars: int = 500) -> str:
    """Return *text* truncated to *max_chars* with an ellipsis if needed."""
    if len(text) <= max_chars:
        return text
    return text[:max_chars] + "…"
