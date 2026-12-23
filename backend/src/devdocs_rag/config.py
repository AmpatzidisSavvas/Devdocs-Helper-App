import os
from pathlib import Path
from dotenv import load_dotenv


BACKEND_DIR = Path(__file__).resolve().parents[2]


def _resolve_path(env_val: str, default_rel: str) -> Path:
    p = Path(env_val or default_rel)
    if p.is_absolute():
        return p
    return BACKEND_DIR / p

class Settings:
    GEMINI_API_KEY: str = os.getenv("GEMINI_API_KEY", "")
    GEMINI_EMBEDDING_MODEL: str = os.getenv("GEMINI_EMBEDDING_MODEL", "gemini-embedding-001")
    GEMINI_GENERATION_MODEL: str = os.getenv("GEMINI_GENERATION_MODEL", "gemini-3.5-flash-lite")

    OLLAMA_BASE_URL: str = os.getenv("OLLAMA_BASE_URL", "http://localhost:11434").rstrip("/")
    OLLAMA_GENERATION_MODEL: str = os.getenv("OLLAMA_GENERATION_MODEL", "llama3.2:1b ")
    OLLAMA_EMBEDDING_MODEL: str = os.getenv("OLLAMA_EMBEDDING_MODEL", "embeddinggemma-2:270m")

    DEFAULT_PROVIDER: str = os.getenv("DEFAULT_PROVIDER", "ollama").lower()
    DOCS_DIR: Path = _resolve_path(os.getenv("DOCS_DIR", ""), "data/docs")
    STORAGE_DIR: Path = _resolve_path(os.getenv("STORAGE_DIR", ""), "storage")
    TOP_K: int = int(os.getenv("TOP_K", "4"))
    MIN_SIMILARITY: float = float(os.getenv("MIN_SIMILARITY", "0.30"))


settings = Settings()