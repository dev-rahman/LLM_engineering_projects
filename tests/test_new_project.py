"""Tests for the `scripts/new_project.py` scaffold utility."""

from __future__ import annotations

from pathlib import Path

import pytest

from scripts.new_project import create_project, normalize_slug


@pytest.mark.parametrize(
    ("raw", "expected"),
    [
        ("Prompt-Eval", "prompt_eval"),
        ("rag   chatbot", "rag_chatbot"),
        ("agent_v2", "agent_v2"),
    ],
)
def test_normalize_slug_valid(raw: str, expected: str) -> None:
    assert normalize_slug(raw) == expected


@pytest.mark.parametrize("raw", ["", "123_demo", "class", "bad/name", "---"])
def test_normalize_slug_invalid(raw: str) -> None:
    with pytest.raises(ValueError, match="Invalid project name"):
        normalize_slug(raw)


def test_create_project_writes_expected_files(tmp_path: Path) -> None:
    project_dir = create_project("RAG-Demo", description="Simple RAG test.", base_dir=tmp_path)

    assert project_dir == tmp_path / "rag_demo"
    assert (project_dir / "main.py").is_file()
    assert (project_dir / "test_main.py").is_file()
    assert (project_dir / "README.md").is_file()
    assert "Simple RAG test." in (project_dir / "README.md").read_text(encoding="utf-8")


def test_create_project_uses_default_description(tmp_path: Path) -> None:
    project_dir = create_project("mini_agent", base_dir=tmp_path)
    readme = (project_dir / "README.md").read_text(encoding="utf-8")
    assert "Starter LLM engineering project: Mini Agent." in readme


def test_create_project_refuses_overwrite(tmp_path: Path) -> None:
    create_project("duplicate_app", base_dir=tmp_path)
    with pytest.raises(FileExistsError, match="already exists"):
        create_project("duplicate_app", base_dir=tmp_path)
