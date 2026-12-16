"""Tests for the hello_world project."""

from projects.hello_world.main import run


def test_run() -> None:
    assert run() == "hello_world ready"
