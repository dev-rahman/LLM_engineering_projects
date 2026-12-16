# Contributing

Short guidelines for keeping this repository clean and easy to maintain as projects grow.

## Keep Code DRY

- **Reuse `llm_common`:** Use `get_settings()`, `get_logger()`, and the shared path constants instead of repeating `load_dotenv()`, `logging.basicConfig()`, or `Path(__file__).parents[...]`.
- **Promote on reuse:** Once a helper, client wrapper, or retry/prompt utility is needed in two projects, extract it into a focused module under `src/llm_common/` with unit tests in `tests/`.
- **Scaffold new projects:** Use `make new NAME=<slug>` instead of copying and editing an older project folder.
- **Single source of truth:** Keep tool settings (Ruff, pytest) in `pyproject.toml` and share commands through `Makefile`.

## Naming & Layout

- Place each project in `projects/<snake_case_name>/` (must start with a letter and be a valid Python identifier).
- Include a brief `README.md` explaining what the project does and any extra environment variables or optional dependency groups it requires.
- Keep project-specific tests alongside the project (`test_main.py` or `tests/`).

## Before Committing

1. Never commit real secrets, API keys, `.env` files, or large datasets/model weights.
2. Run `make check` (or `make format && make check`) and make sure everything passes.
3. Keep `uv.lock` committed whenever you change dependencies in `pyproject.toml`.
4. Write concise, descriptive commit messages (e.g., `Add prompt evaluation project`).
