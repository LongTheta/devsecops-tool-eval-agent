"""Tests for security validation."""

import pytest

from tool_evaluation_agent.security import (
    safe_evaluation_id,
    validate_tool_description,
    validate_tool_name,
)


def test_validate_tool_name_valid() -> None:
    assert validate_tool_name("Trivy") == "Trivy"
    assert validate_tool_name("Sonatype Nexus Repository") == "Sonatype Nexus Repository"


def test_validate_tool_name_empty() -> None:
    with pytest.raises(ValueError, match="empty"):
        validate_tool_name("")


def test_validate_tool_name_too_long() -> None:
    with pytest.raises(ValueError, match="256"):
        validate_tool_name("x" * 257)


def test_validate_tool_description_none() -> None:
    assert validate_tool_description(None) is None


def test_validate_tool_description_too_long() -> None:
    with pytest.raises(ValueError, match="2000"):
        validate_tool_description("x" * 2001)


def test_safe_evaluation_id() -> None:
    assert "trivy" in safe_evaluation_id("Trivy")
    assert safe_evaluation_id("My Tool v2.0").replace("_", "").replace("-", "").isalnum() or "_" in safe_evaluation_id("My Tool v2.0")
