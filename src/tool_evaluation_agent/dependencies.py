"""Agent dependency injection model."""

from dataclasses import dataclass
from pathlib import Path
from typing import Any

from tool_evaluation_agent.config import get_output_directory, get_prompt_templates_path


@dataclass
class ToolEvalDependencies:
    """Dependencies injected into the agent for tool evaluation."""

    tool_name: str
    tool_description: str | None = None
    repository_path: Path | None = None
    prompt_templates_path: Path | None = None
    gitlab_token: str | None = None
    output_directory: Path | None = None
    previous_evaluation: dict[str, Any] | None = None
    previous_assessment: dict[str, Any] | None = None
    # Environment context for richer evaluation (Integration Fit, Data Hydration, Security)
    environment: str | None = None
    stack: str | None = None
    hosting_model: str | None = None
    data_sources: str | None = None
    compliance_constraints: str | None = None
    integrations: str | None = None

    def __post_init__(self) -> None:
        """Resolve defaults from config if not set."""
        if self.prompt_templates_path is None:
            self.prompt_templates_path = get_prompt_templates_path()
        if self.output_directory is None:
            self.output_directory = get_output_directory()
