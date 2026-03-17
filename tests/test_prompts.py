"""Tests for prompt loading and context building."""

from pathlib import Path

from tool_evaluation_agent.dependencies import ToolEvalDependencies
from tool_evaluation_agent.prompts import build_evaluation_context, load_prompt_template


def test_build_evaluation_context_basic() -> None:
    deps = ToolEvalDependencies(tool_name="Trivy", tool_description="Container scanner")
    ctx = build_evaluation_context(deps)
    assert "Trivy" in ctx
    assert "Container scanner" in ctx


def test_build_evaluation_context_with_environment() -> None:
    deps = ToolEvalDependencies(
        tool_name="Argo CD",
        tool_description="GitOps",
        environment="FedRAMP Moderate",
        stack="EKS, GitLab",
        compliance_constraints="RBAC required",
    )
    ctx = build_evaluation_context(deps)
    assert "FedRAMP" in ctx
    assert "EKS" in ctx
    assert "RBAC" in ctx


def test_load_prompt_template_grading(tmp_path: Path) -> None:
    prompt_dir = tmp_path / "prompts"
    prompt_dir.mkdir()
    (prompt_dir / "Tool_Grading_Prompt.md").write_text("# Grading\n\nTool: [Insert Tool Name]")
    deps = ToolEvalDependencies(
        tool_name="Test",
        prompt_templates_path=prompt_dir,
    )
    content = load_prompt_template(deps, "grading")
    assert "Test" not in content  # Placeholder replaced by workflow, not loader
    assert "[Insert Tool Name]" in content or "Grading" in content


def test_load_prompt_template_fallback(tmp_path: Path) -> None:
    deps = ToolEvalDependencies(
        tool_name="FallbackTool",
        prompt_templates_path=tmp_path / "nonexistent",
    )
    content = load_prompt_template(deps, "grading")
    assert "FallbackTool" in content or "Tool" in content
