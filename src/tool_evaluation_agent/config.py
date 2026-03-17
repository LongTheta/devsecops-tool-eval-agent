"""Configuration from environment and defaults."""

import os
from pathlib import Path


def _get_path(key: str, default: Path) -> Path:
    """Read path from env; resolve relative to cwd."""
    val = os.environ.get(key)
    if val is None or val == "":
        return default
    p = Path(val)
    return p if p.is_absolute() else Path.cwd() / p


def get_prompt_templates_path() -> Path:
    """Path to prompt templates. Default: prompts/."""
    return _get_path("PROMPT_TEMPLATES_PATH", Path("prompts"))


def get_output_directory() -> Path:
    """Path for evaluation artifacts. Default: evaluations/."""
    return _get_path("OUTPUT_DIRECTORY", Path("evaluations"))


def get_default_model() -> str:
    """Default LLM model. Default: openai:gpt-4o."""
    return os.environ.get("DEFAULT_MODEL", "openai:gpt-4o")
