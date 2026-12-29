from functools import cache
from pathlib import Path
from pydantic_settings import BaseSettings, SettingsConfigDict


BASE_DIR = Path(__file__).resolve().parent.parent


class Settings(BaseSettings):
    chat_model_api_key: str
    chat_model: str = "gemini-3.6-flash"
    chat_model_provider: str = "google_genai"
    embedding_model: str = "gemini-embedding-001"
    embedding_dimensions: int = 768
    database_url: str
    max_distance: float = 0.25
    max_question_chars: int = 2000
    rate_limit_requests: int = 60
    rate_limit_window_seconds: int = 60
    langfuse_enabled: bool = False

    model_config = SettingsConfigDict(
        env_file = BASE_DIR / ".env",
        case_sensitive=False,
        extra="ignore"
    )


settings = Settings()
