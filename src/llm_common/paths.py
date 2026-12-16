"""Shared repository paths so projects avoid repeating relative path traversal."""

from pathlib import Path

ROOT_DIR: Path = Path(__file__).resolve().parents[2]
PROJECTS_DIR: Path = ROOT_DIR / "projects"
DATA_DIR: Path = ROOT_DIR / "data"
ENV_FILE: Path = ROOT_DIR / ".env"
