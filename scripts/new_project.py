"""Scaffold a new small project under `projects/` without copying boilerplate."""

from __future__ import annotations

import argparse
import keyword
import re
from pathlib import Path

from llm_common.paths import PROJECTS_DIR

SLUG_PATTERN = re.compile(r"[a-z][a-z0-9_]*")


def normalize_slug(raw_name: str) -> str:
    """Convert a user-supplied name into a valid snake_case Python identifier."""
    slug = re.sub(r"[-\s]+", "_", raw_name.strip().lower()).strip("_")
    if not SLUG_PATTERN.fullmatch(slug) or keyword.iskeyword(slug):
        msg = (
            f"Invalid project name {raw_name!r}. Use letters, digits, and underscores/hyphens, "
            "starting with a letter (and not a Python keyword)."
        )
        raise ValueError(msg)
    return slug


def render_templates(slug: str, description: str) -> dict[str, str]:
    """Return the relative file paths and contents for a new project."""
    title = slug.replace("_", " ").title()
    summary = description.strip() or f"Starter LLM engineering project: {title}."
    return {
        "main.py": (
            f'"""{summary}"""\n\n'
            "from llm_common import get_logger, get_settings\n\n"
            "logger = get_logger(__name__)\n\n\n"
            "def run() -> str:\n"
            f'    """Run the {slug} project."""\n'
            "    settings = get_settings()\n"
            f'    logger.info("Running {slug} in %s mode", settings.environment)\n'
            f'    return "{slug} ready"\n\n\n'
            "def main() -> None:\n"
            '    """CLI entry point."""\n'
            "    print(run())\n\n\n"
            'if __name__ == "__main__":\n'
            "    main()\n"
        ),
        "test_main.py": (
            f'"""Tests for the {slug} project."""\n\n'
            f"from projects.{slug}.main import run\n\n\n"
            "def test_run() -> None:\n"
            f'    assert run() == "{slug} ready"\n'
        ),
        "README.md": (
            f"# {title}\n\n"
            f"{summary}\n\n"
            "## Run\n\n"
            "```bash\n"
            f"uv run projects/{slug}/main.py\n"
            "```\n\n"
            "## Test\n\n"
            "```bash\n"
            f"uv run pytest projects/{slug}\n"
            "```\n"
        ),
    }


def create_project(name: str, description: str = "", base_dir: Path = PROJECTS_DIR) -> Path:
    """Create a new project directory populated with starter files."""
    slug = normalize_slug(name)
    project_dir = base_dir / slug
    if project_dir.exists():
        msg = f"Project already exists: {project_dir}"
        raise FileExistsError(msg)

    project_dir.mkdir(parents=True)
    for rel_path, content in render_templates(slug, description).items():
        (project_dir / rel_path).write_text(content, encoding="utf-8")
    return project_dir


def main(argv: list[str] | None = None) -> int:
    """Parse CLI arguments and scaffold the requested project."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("name", help="Project name (normalized to snake_case).")
    parser.add_argument("--description", default="", help="Short project description.")
    args = parser.parse_args(argv)

    try:
        project_dir = create_project(args.name, description=args.description)
    except (FileExistsError, ValueError) as exc:
        parser.exit(status=1, message=f"Error: {exc}\n")

    print(f"Created {project_dir.relative_to(PROJECTS_DIR.parent)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
