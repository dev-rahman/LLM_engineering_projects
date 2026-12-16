"""Tests for the shared `llm_common` package."""

from __future__ import annotations

import logging
from pathlib import Path

import pytest
from pydantic import SecretStr, ValidationError

from llm_common import (
    DATA_DIR,
    ENV_FILE,
    PROJECTS_DIR,
    ROOT_DIR,
    Settings,
    get_logger,
    get_settings,
)


def test_shared_paths_anchor_at_repo_root() -> None:
    expected_root = Path(__file__).resolve().parent.parent
    assert ROOT_DIR == expected_root
    assert PROJECTS_DIR == expected_root / "projects"
    assert DATA_DIR == expected_root / "data"
    assert ENV_FILE == expected_root / ".env"


def test_settings_defaults_and_level_normalization(monkeypatch: pytest.MonkeyPatch) -> None:
    for var in ("ENVIRONMENT", "LOG_LEVEL", "DEFAULT_MODEL", "OPENAI_API_KEY"):
        monkeypatch.delenv(var, raising=False)
    monkeypatch.setenv("LOG_LEVEL", "debug")

    settings = Settings(_env_file=None)
    assert settings.environment == "development"
    assert settings.log_level == "DEBUG"
    assert settings.default_model == ""


def test_settings_rejects_invalid_log_level() -> None:
    with pytest.raises(ValidationError):
        Settings(_env_file=None, log_level="VERBOSE")  # type: ignore[arg-type]


def test_require_secret_returns_value_and_masks_repr() -> None:
    settings = Settings(_env_file=None, openai_api_key=SecretStr("example-key-not-real"))
    assert "example-key-not-real" not in repr(settings)
    assert settings.require_secret("openai_api_key") == "example-key-not-real"


@pytest.mark.parametrize(
    ("field_name", "value", "match"),
    [
        ("openai_api_key", None, "OPENAI_API_KEY"),
        ("openai_api_key", SecretStr("   "), "OPENAI_API_KEY"),
        ("unknown_key", None, "Unknown setting field"),
    ],
)
def test_require_secret_errors(field_name: str, value: SecretStr | None, match: str) -> None:
    kwargs = {"openai_api_key": value} if field_name == "openai_api_key" else {}
    settings = Settings(_env_file=None, **kwargs)
    with pytest.raises(ValueError, match=match):
        settings.require_secret(field_name)


def test_settings_can_be_subclassed_with_env_file(tmp_path: Path) -> None:
    env_file = tmp_path / ".env"
    env_file.write_text("CUSTOM_TOP_K=7\n", encoding="utf-8")

    class RagSettings(Settings):
        custom_top_k: int = 3

    assert RagSettings(_env_file=env_file).custom_top_k == 7


def test_get_settings_is_cached_and_clearable(monkeypatch: pytest.MonkeyPatch) -> None:
    get_settings.cache_clear()
    monkeypatch.setenv("ENVIRONMENT", "test-one")
    first = get_settings()
    assert first.environment == "test-one"

    monkeypatch.setenv("ENVIRONMENT", "test-two")
    assert get_settings() is first

    get_settings.cache_clear()
    assert get_settings().environment == "test-two"
    get_settings.cache_clear()


def test_get_logger_sets_level_and_avoids_duplicate_handlers() -> None:
    root = logging.getLogger()
    initial_count = len(root.handlers)

    logger = get_logger("llm_common.test_logger", level="warning")
    get_logger("llm_common.test_logger", level="warning")

    assert logger.level == logging.WARNING
    assert len(root.handlers) == max(initial_count, 1)
