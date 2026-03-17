"""Pydantic models for structured evaluation outputs."""

from datetime import datetime
from enum import Enum
from typing import Any
from uuid import uuid4

from pydantic import BaseModel, Field


class RunMetadata(BaseModel):
    """Lightweight observability metadata for evaluation runs."""

    run_id: str = Field(default_factory=lambda: str(uuid4()))
    start_time: str = Field(default_factory=lambda: datetime.utcnow().isoformat() + "Z")
    end_time: str = ""
    duration_seconds: float = 0.0
    model: str = "openai:gpt-4o"
    success: bool = True
    tool_name: str = ""
    evaluation_id: str = ""
    output_path: str = ""


class Verdict(str, Enum):
    """Recommendation verdict for tool adoption."""

    ADOPT = "ADOPT"
    PILOT = "PILOT"
    REJECT = "REJECT"


class Grade(str, Enum):
    """Letter grade for tool evaluation."""

    A_PLUS = "A+"
    A = "A"
    A_MINUS = "A-"
    B_PLUS = "B+"
    B = "B"
    B_MINUS = "B-"
    C_PLUS = "C+"
    C = "C"
    C_MINUS = "C-"
    D = "D"
    F = "F"


class CategoryScore(BaseModel):
    """Score for a single evaluation category."""

    category: str
    score: float = Field(ge=0.0, le=10.0, description="Score 0-10")
    justification: str


class DataHydrationAssessment(BaseModel):
    """Data hydration readiness assessment for tool adoption."""

    readiness_score: float = Field(ge=0.0, le=10.0, description="Overall data hydration readiness 1-10")
    key_blockers: list[str] = Field(default_factory=list, description="Data-related blockers")
    transformation_effort: str = Field(
        default="",
        description="Low / Medium / High — effort to normalize, enrich, or correlate data",
    )
    correlation_difficulty: str = Field(
        default="",
        description="Low / Medium / High — difficulty of correlating data across systems",
    )
    timeline_risk: str = Field(
        default="",
        description="Low / Medium / High — risk that data issues delay implementation",
    )


class ToolEvaluationOutput(BaseModel):
    """Structured output from Tool Grading Prompt."""

    tool_name: str
    final_grade: Grade
    total_score: float = Field(ge=0.0, le=10.0)
    category_scores: list[CategoryScore]
    data_hydration_assessment: DataHydrationAssessment | None = Field(
        default=None,
        description="Data hydration readiness; required when grading with Tool Grading Prompt v2",
    )
    verdict: Verdict
    licensing_status: dict[str, Any] = Field(default_factory=dict)
    executive_summary: str
    evaluation_date: str
    full_evaluation: str = ""


class GradeImprovementOutput(BaseModel):
    """Structured output from Grade Improvement Assessment."""

    tool_name: str
    current_grade: Grade
    current_score: float
    target_grade: Grade = Grade.A_MINUS
    target_score: float = 8.5
    comparison_table: dict[str, str] = Field(
        default_factory=dict,
        description="Criterion -> Winner (Tool vs In-House)",
    )
    in_house_wins_count: int = Field(ge=0)
    recommendation: str
    full_assessment: str = ""


class InHouseImplementationOutput(BaseModel):
    """Structured output from In-House Implementation Executive Summary."""

    project_name: str
    total_budget: float = Field(ge=0)
    timeline_months: int = Field(ge=1)
    phases: list[dict[str, Any]] = Field(default_factory=list)
    existing_features: list[dict[str, Any]] = Field(default_factory=list)
    new_features: list[dict[str, Any]] = Field(default_factory=list)
    enhancement_features: list[dict[str, Any]] = Field(default_factory=list)
    full_summary: str = ""
