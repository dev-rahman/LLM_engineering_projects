"""Minimal starter project demonstrating llm_common."""

from llm_common import get_logger, get_settings

logger = get_logger(__name__)


def run() -> str:
    """Run the hello_world project."""
    settings = get_settings()
    logger.info("Running hello_world in %s mode", settings.environment)
    return "hello_world ready"


def main() -> None:
    """CLI entry point."""
    print(run())


if __name__ == "__main__":
    main()
