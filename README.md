# LLM_engineering_projects

[![CI](https://github.com/dev-rahman/LLM_engineering_projects/actions/workflows/ci.yml/badge.svg)](https://github.com/dev-rahman/LLM_engineering_projects/actions/workflows/ci.yml)

A clean monorepo for building multiple small LLM engineering projects in Python with a single [uv](https://docs.astral.sh/uv/) environment and a shared helper package (`llm_common`) to avoid repeating boilerplate.

## Repository Layout

```text
.
├── .github/workflows/ci.yml   # Runs lint, format check, and tests on push/PR
├── .vscode/                   # Workspace interpreter, pytest, and Ruff defaults
├── projects/                  # Independent small projects (one folder each)
│   └── hello_world/           # Minimal example wired to llm_common
├── scripts/
│   └── new_project.py         # Scaffolds a new project folder without copy-pasting
├── src/
│   └── llm_common/            # Reusable package (paths, settings, logging)
├── tests/                     # Unit tests for shared utilities and tooling
├── .editorconfig              # Shared editor formatting rules
├── .env.example               # Template for local environment variables
├── .pre-commit-config.yaml    # Local Ruff + file hygiene & secret checks
├── .python-version            # Pinned Python version (3.12)
├── CONTRIBUTING.md            # Conventions and DRY guidelines
├── Makefile                   # Shortcuts for common tasks
├── pyproject.toml             # Single source of truth for metadata, deps, Ruff, pytest
└── uv.lock                    # Locked dependency versions
```

## Prerequisites

- [uv](https://docs.astral.sh/uv/getting-started/installation/) (automatically manages Python `3.12` from `.python-version`)
- `git` and `make`

## Quick Start

```bash
git clone https://github.com/dev-rahman/LLM_engineering_projects.git
cd LLM_engineering_projects
make setup
```

`make setup` runs `uv sync --dev`, copies `.env.example` to `.env` if missing, and installs the `pre-commit` hook.

Run the starter project:

```bash
uv run projects/hello_world/main.py
```

## Common Commands

Run `make help` to see all shortcuts:

| Command | Description |
| --- | --- |
| `make setup` | Sync `.venv`, create `.env` from `.env.example`, install pre-commit hooks |
| `make new NAME=my_project DESC="..."` | Create a new project under `projects/my_project/` |
| `make format` | Auto-fix lint issues and format code with Ruff |
| `make lint` | Run Ruff lint and format checks (no edits) |
| `make test` | Run `pytest` across `tests/` and `projects/` |
| `make check` | Run all CI checks (`lint` + `test`) locally |
| `make clean` | Remove local cache directories |

## Adding a New Project

Generate a folder with `main.py`, `test_main.py`, and `README.md`:

```bash
make new NAME=prompt_eval DESC="Compare prompt variants side by side."
uv run projects/prompt_eval/main.py
uv run pytest projects/prompt_eval
```

Project names are normalized to lowercase `snake_case` Python identifiers (hyphens and spaces become underscores) so every project stays cleanly importable in tests as `projects.<name>`.

## Reusing `llm_common`

`src/llm_common` is installed in editable mode inside `.venv`, so any project can import it directly without touching `sys.path`:

```python
from llm_common import DATA_DIR, Settings, get_logger, get_settings

logger = get_logger(__name__)
settings = get_settings()
api_key = settings.require_secret("openai_api_key")


# Extend Settings when a single project needs extra variables:
class EvalSettings(Settings):
    eval_dataset: str = str(DATA_DIR / "eval.jsonl")
```

When you write a helper used by more than one project, move it into `src/llm_common/` instead of duplicating it.

## Managing Dependencies

Add shared packages:

```bash
uv add openai
```

Add heavier packages for a specific project as an optional extra so base installs stay lightweight:

```bash
uv add --optional rag chromadb
uv sync --extra rag --dev
```

Add development-only tools:

```bash
uv add --dev httpx
```

## Environment Variables & Secrets

- Copy `.env.example` to `.env` and store API keys there (`.env` is gitignored).
- Never hardcode secrets or commit `.env`, `.pem`, or `.key` files.
- API keys in `Settings` use Pydantic's `SecretStr` so they are masked if logged or printed.
- Store temporary datasets, embeddings, and local databases in `data/` (gitignored).

## License

MIT — see [LICENSE](LICENSE).
