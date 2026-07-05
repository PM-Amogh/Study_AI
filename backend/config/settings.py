from pydantic_settings import BaseSettings
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent.parent

class Settings(BaseSettings):
    HOST: str = "127.0.0.1"
    PORT: int = 8000
    CORS_ORIGINS: list[str] = ["http://localhost:5173"]

    OLLAMA_BASE_URL: str = "http://localhost:11434"
    OLLAMA_MODEL: str = "llama2"

    EMBEDDING_MODEL: str = "sentence-transformers/all-MiniLM-L6-v2"
    VECTOR_STORE_TYPE: str = "chromadb"

    DATABASE_PATH: Path = BASE_DIR / "data" / "sessions.db"

    UPLOAD_DIR: Path = BASE_DIR / "data" / "uploads"
    VECTOR_DB_DIR: Path = BASE_DIR / "data" / "vector_db"

    ENABLE_VOICE: bool = False
    ENABLE_TTS: bool = False

    MAX_FILE_SIZE_MB: int = 50
    SESSION_EXPIRY_DAYS: int = 30

    class Config:
        env_file = ".env"
        case_sensitive = True

settings = Settings()

for dir_path in [settings.UPLOAD_DIR, settings.VECTOR_DB_DIR]:
    dir_path.mkdir(parents=True, exist_ok=True)