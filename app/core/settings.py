# app/core/settings.py
from __future__ import annotations

from functools import lru_cache
from pydantic import SecretStr
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    """
    Centralized, typed configuration.
    Values are loaded from environment variables, plus `.env` if present.
    """

    # App
    app_name: str = "agentHub"
    log_level: str = "INFO"  # e.g. DEBUG/INFO/WARNING/ERROR

    # Infrastructure
    db_url: str = "postgresql+psycopg://user:pass@localhost:5432/agenthub"
    redis_url: str = "redis://localhost:6379/0"

    # LLM
    llm_base_url: str = "http://localhost:11434/v1"
    llm_api_key: SecretStr | None = "ollama"
    llm_model: str = "llama3.2:3b"  

    model_config = SettingsConfigDict(
        env_file=".env",            # <-- this is the “reads .env” part
        env_file_encoding="utf-8",
        extra="ignore",             # ignore unknown env vars (safer in real envs)
    )


@lru_cache(maxsize=1)
def get_settings() -> Settings:
    """
    Cached settings instance (created once per process).
    """
    return Settings()
