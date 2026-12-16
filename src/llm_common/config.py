"""Centralized environment-backed configuration shared across projects."""

from functools import lru_cache
from typing import Literal

from pydantic import SecretStr, field_validator
from pydantic_settings import BaseSettings, SettingsConfigDict

from llm_common.paths import ENV_FILE

LogLevel = Literal["DEBUG", "INFO", "WARNING", "ERROR", "CRITICAL"]


class Settings(BaseSettings):
    """Base settings loaded from the repository root `.env` file and environment.

    Individual projects needing extra variables can subclass `Settings` without
    repeating `model_config`.
    """

    model_config = SettingsConfigDict(
        env_file=ENV_FILE,
        env_file_encoding="utf-8",
        extra="ignore",
    )

    environment: str = "development"
    log_level: LogLevel = "INFO"
    default_model: str = ""

    openai_api_key: SecretStr | None = None
    anthropic_api_key: SecretStr | None = None
    gemini_api_key: SecretStr | None = None

    @field_validator("log_level", mode="before")
    @classmethod
    def _normalize_log_level(cls, value: object) -> object:
        return value.strip().upper() if isinstance(value, str) else value

    def require_secret(self, field_name: str) -> str:
        """Return a configured secret's plain value or raise a clear error."""
        if field_name not in type(self).model_fields:
            msg = f"Unknown setting field: {field_name!r}"
            raise ValueError(msg)

        value = getattr(self, field_name)
        secret = value.get_secret_value().strip() if isinstance(value, SecretStr) else ""
        if not secret:
            env_var = field_name.upper()
            msg = f"Missing required setting {env_var}. Set it in {ENV_FILE.name} or your shell."
            raise ValueError(msg)
        return secret


@lru_cache(maxsize=1)
def get_settings() -> Settings:
    """Return cached settings (call `get_settings.cache_clear()` in tests)."""
    return Settings()
