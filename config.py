import os
from pathlib import Path

from dotenv import load_dotenv


PROJECT_ROOT = Path(__file__).resolve().parent
load_dotenv(PROJECT_ROOT / ".env")

OLLAMA_BASE_URL = (
    os.getenv("OLLAMA_BASE_URL", "http://127.0.0.1:11434").strip().rstrip("/")
    or "http://127.0.0.1:11434"
)
OLLAMA_CHAT_MODEL = os.getenv("OLLAMA_CHAT_MODEL", "llama3.2").strip() or "llama3.2"
OLLAMA_EMBEDDING_MODEL = (
    os.getenv("OLLAMA_EMBEDDING_MODEL", "nomic-embed-text").strip()
    or "nomic-embed-text"
)

_vectorstore_path = Path(os.getenv("VECTORSTORE_PATH", "vectorstore"))
VECTORSTORE_PATH = (
    _vectorstore_path
    if _vectorstore_path.is_absolute()
    else PROJECT_ROOT / _vectorstore_path
)
