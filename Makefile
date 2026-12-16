.PHONY: help setup new lint format test check clean

help: ## Show available commands
	@awk 'BEGIN {FS = ":.*## "} /^[a-zA-Z_-]+:.*## / {printf "  %-10s %s\n", $$1, $$2}' $(MAKEFILE_LIST)

setup: ## Sync environment, create .env if missing, and install git hooks
	uv sync --dev
	@test -f .env || cp .env.example .env
	uv run pre-commit install

new: ## Scaffold a project (usage: make new NAME=my_project [DESC="..."])
	@test -n "$(NAME)" || (echo "Usage: make new NAME=my_project [DESC=\"...\"]" && exit 1)
	uv run scripts/new_project.py "$(NAME)" --description "$(DESC)"

lint: ## Run Ruff linter and format check
	uv run ruff check .
	uv run ruff format --check .

format: ## Auto-fix lint issues and format code with Ruff
	uv run ruff check --fix .
	uv run ruff format .

test: ## Run pytest across shared utilities and projects
	uv run pytest

check: lint test ## Run all CI checks locally

clean: ## Remove local cache directories
	rm -rf .pytest_cache .ruff_cache .mypy_cache htmlcov .coverage
