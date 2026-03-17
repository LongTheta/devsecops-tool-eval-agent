"""Tests for Pydantic output models."""

import pytest
from pydantic import ValidationError

from tool_evaluation_agent.models import (
    CategoryScore,
    DataHydrationAssessment,
    Grade,
    GradeImprovementOutput,
    ToolEvaluationOutput,
    Verdict,
)


def test_category_score_valid() -> None:
    cs = CategoryScore(category="Problem Fit", score=8.5, justification="Good fit")
    assert cs.category == "Problem Fit"
    assert cs.score == 8.5


def test_category_score_bounds() -> None:
    with pytest.raises(ValidationError):
        CategoryScore(category="X", score=11.0, justification="")
    with pytest.raises(ValidationError):
        CategoryScore(category="X", score=-1.0, justification="")


def test_data_hydration_assessment_defaults() -> None:
    dha = DataHydrationAssessment(readiness_score=7.0)
    assert dha.readiness_score == 7.0
    assert dha.key_blockers == []
    assert dha.transformation_effort == ""


def test_data_hydration_assessment_full() -> None:
    dha = DataHydrationAssessment(
        readiness_score=6.5,
        key_blockers=["Schema mismatch"],
        transformation_effort="Medium",
        correlation_difficulty="High",
        timeline_risk="Medium",
    )
    assert dha.readiness_score == 6.5
    assert len(dha.key_blockers) == 1


def test_tool_evaluation_output_minimal() -> None:
    out = ToolEvaluationOutput(
        tool_name="Test Tool",
        final_grade=Grade.B,
        total_score=7.5,
        category_scores=[CategoryScore(category="Fit", score=8.0, justification="Good")],
        verdict=Verdict.ADOPT,
        executive_summary="Summary",
        evaluation_date="2025-01-01",
    )
    assert out.tool_name == "Test Tool"
    assert out.verdict == Verdict.ADOPT
    assert out.data_hydration_assessment is None


def test_grade_improvement_output() -> None:
    out = GradeImprovementOutput(
        tool_name="Test",
        current_grade=Grade.C,
        current_score=5.0,
        in_house_wins_count=4,
        recommendation="Pilot first",
    )
    assert out.in_house_wins_count == 4
    assert out.target_score == 8.5
