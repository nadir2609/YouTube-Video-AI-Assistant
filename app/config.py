"""Centralized configuration — loads .env and exposes all settings."""

import os
from dotenv import load_dotenv

load_dotenv()

# ── API Keys ──────────────────────────────────────────────────────────────────
HUGGINGFACE_API_KEY: str = os.environ.get("HUGGINGFACEHUB_API_KEY", "")
OPENAI_API_KEY: str = os.environ.get("OPENAI_API_KEY", "")

# ── Embedding model ──────────────────────────────────────────────────────────
EMBEDDING_MODEL: str = "sentence-transformers/all-MiniLM-L6-v2"

# ── LLM ──────────────────────────────────────────────────────────────────────
LLM_MODEL: str = "openai/gpt-oss-120b"
LLM_BASE_URL: str = "https://openrouter.ai/api/v1"

# ── Text splitting ───────────────────────────────────────────────────────────
CHUNK_SIZE: int = 1000
CHUNK_OVERLAP: int = 200

# ── Retriever ────────────────────────────────────────────────────────────────
SEARCH_TYPE: str = "similarity"
SEARCH_K: int = 3

# ── Paths ────────────────────────────────────────────────────────────────────
DATA_DIR: str = os.path.join(os.path.dirname(os.path.dirname(__file__)), "data")
TRANSCRIPTS_DIR: str = os.path.join(DATA_DIR, "transcripts")
VECTORDB_DIR: str = os.path.join(DATA_DIR, "vectordb")
