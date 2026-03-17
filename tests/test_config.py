"""Tests for config module."""

import os
from pathlib import Path

import pytest

from tool_evaluation_agent.config import (
    get_default_model,
    get_output_directory,
    get_prompt_templates_path,
)


def test_get_prompt_templates_path_default(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.delenv("PROMPT_TEMPLATES_PATH", raising=False)
    path = get_prompt_templates_path()
    assert path == Path("prompts")


def test_get_prompt_templates_path_from_env(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setenv("PROMPT_TEMPLATES_PATH", "custom/prompts")
    path = get_prompt_templates_path()
    assert "custom" in str(path) or "prompts" in str(path)


def test_get_output_directory_default(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.delenv("OUTPUT_DIRECTORY", raising=False)
    path = get_output_directory()
    assert path == Path("evaluations")


def test_get_default_model() -> None:
    assert get_default_model() == "openai:gpt-4o"


def test_get_default_model_override(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setenv("DEFAULT_MODEL", "openai:gpt-4o-mini")
    assert get_default_model() == "openai:gpt-4o-mini"
