"""Shared logging setup to avoid repeated `logging.basicConfig` boilerplate."""

import logging

from llm_common.config import get_settings

DEFAULT_LOG_FORMAT = "%(asctime)s | %(levelname)-8s | %(name)s | %(message)s"
DEFAULT_DATE_FORMAT = "%Y-%m-%d %H:%M:%S"


def configure_logging(level: str | None = None, *, force: bool = False) -> None:
    """Configure root logging once using `level` or `Settings.log_level`."""
    root = logging.getLogger()
    if root.handlers and not force:
        return

    resolved_level = (level or get_settings().log_level).upper()
    logging.basicConfig(
        level=resolved_level,
        format=DEFAULT_LOG_FORMAT,
        datefmt=DEFAULT_DATE_FORMAT,
        force=force,
    )


def get_logger(name: str, level: str | None = None) -> logging.Logger:
    """Return a logger, initializing default formatting if not yet configured."""
    configure_logging(level=level)
    logger = logging.getLogger(name)
    if level is not None:
        logger.setLevel(level.upper())
    return logger
