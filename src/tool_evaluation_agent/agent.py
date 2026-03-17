"""Pydantic AI agents for tool grading, grade improvement, and in-house summary."""

from pydantic_ai import Agent

from tool_evaluation_agent.dependencies import ToolEvalDependencies
from tool_evaluation_agent.models import (
    GradeImprovementOutput,
    InHouseImplementationOutput,
    ToolEvaluationOutput,
)

SYSTEM_PROMPT = (
    "You are a Senior DevSecOps Architect and Financial Analyst "
    "specializing in evaluating DevSecOps tools for enterprise "
    "Kubernetes-native environments. You have deep expertise in "
    "CI/CD pipelines, containerization, GitOps workflows (ArgoCD), "
    "and supply chain security. Always respond with valid structured data "
    "matching the requested output schema."
)


def create_grading_agent(model: str = "openai:gpt-4o") -> Agent[ToolEvalDependencies, ToolEvaluationOutput]:
    """Create the tool grading agent (Tool Grading Prompt)."""
    return Agent(
        model,
        deps_type=ToolEvalDependencies,
        output_type=ToolEvaluationOutput,
        system_prompt=SYSTEM_PROMPT,
    )


def create_assessment_agent(model: str = "openai:gpt-4o") -> Agent[ToolEvalDependencies, GradeImprovementOutput]:
    """Create the grade improvement assessment agent."""
    return Agent(
        model,
        deps_type=ToolEvalDependencies,
        output_type=GradeImprovementOutput,
        system_prompt=SYSTEM_PROMPT,
    )


def create_summary_agent(model: str = "openai:gpt-4o") -> Agent[ToolEvalDependencies, InHouseImplementationOutput]:
    """Create the in-house implementation summary agent."""
    return Agent(
        model,
        deps_type=ToolEvalDependencies,
        output_type=InHouseImplementationOutput,
        system_prompt=SYSTEM_PROMPT,
    )
