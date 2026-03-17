"""Full evaluation workflow: Grading → Assessment (if score ≤6) → In-House Summary (if in-house wins ≥6)."""

import logging
import time
from datetime import datetime
from typing import Any

from tenacity import (
    retry,
    retry_if_exception_type,
    stop_after_attempt,
    wait_exponential,
)

from tool_evaluation_agent.agent import (
    create_assessment_agent,
    create_grading_agent,
    create_summary_agent,
)
from tool_evaluation_agent.dependencies import ToolEvalDependencies
from tool_evaluation_agent.models import (
    GradeImprovementOutput,
    InHouseImplementationOutput,
    RunMetadata,
    ToolEvaluationOutput,
)
from tool_evaluation_agent.prompts import build_evaluation_context, load_prompt_template

logger = logging.getLogger(__name__)

# Retry LLM calls on transient failures (rate limit, timeout, connection)
_retry_llm = retry(
    retry=retry_if_exception_type((ConnectionError, TimeoutError)),
    stop=stop_after_attempt(3),
    wait=wait_exponential(multiplier=1, min=2, max=30),
    reraise=True,
)


async def execute_tool_grading(
    deps: ToolEvalDependencies,
    model: str = "openai:gpt-4o",
) -> ToolEvaluationOutput:
    """Run the Tool Grading Prompt and return structured evaluation."""
    prompt_template = load_prompt_template(deps, "grading")
    context = build_evaluation_context(deps)
    full_prompt = prompt_template.replace("[Insert Tool Name]", deps.tool_name)
    full_prompt += f"\n\n## Additional Context:\n{context}"

    logger.info("Starting tool grading", extra={"tool_name": deps.tool_name, "model": model})
    agent = create_grading_agent(model)
    result = await _run_with_retry(agent, full_prompt, deps)
    if result.output is None:
        raise RuntimeError("Grading agent returned no output")
    logger.info(
        "Tool grading complete",
        extra={"tool_name": deps.tool_name, "verdict": result.output.verdict, "score": result.output.total_score},
    )
    return result.output


@_retry_llm
async def _run_agent(agent, prompt: str, deps: ToolEvalDependencies):  # type: ignore[no-untyped-def]
    """Run agent with retry on transient failures."""
    return await agent.run(prompt, deps=deps)


async def _run_with_retry(agent, prompt: str, deps: ToolEvalDependencies):  # type: ignore[no-untyped-def]
    """Run agent with retry on transient failures."""
    return await _run_agent(agent, prompt, deps)


async def execute_grade_improvement_assessment(
    deps: ToolEvalDependencies,
    evaluation_output: ToolEvaluationOutput,
    model: str = "openai:gpt-4o",
) -> GradeImprovementOutput:
    """Run the Grade Improvement Assessment when score ≤ 6.0."""
    if evaluation_output.total_score > 6.0:
        raise ValueError("Grade Improvement Assessment only needed for scores ≤6.0")

    prompt_template = load_prompt_template(deps, "improvement")
    context = f"""
## Tool Evaluation Results:
- Tool: {evaluation_output.tool_name}
- Grade: {evaluation_output.final_grade}
- Score: {evaluation_output.total_score}/10
- Verdict: {evaluation_output.verdict}

## Category Scores:
""" + "\n".join(
        f"- {cs.category}: {cs.score}/10 - {cs.justification}" for cs in evaluation_output.category_scores
    )

    deps = ToolEvalDependencies(
        tool_name=deps.tool_name,
        tool_description=deps.tool_description,
        repository_path=deps.repository_path,
        prompt_templates_path=deps.prompt_templates_path,
        gitlab_token=deps.gitlab_token,
        output_directory=deps.output_directory,
        previous_evaluation=evaluation_output.model_dump(),
        previous_assessment=deps.previous_assessment,
        environment=deps.environment,
        stack=deps.stack,
        hosting_model=deps.hosting_model,
        data_sources=deps.data_sources,
        compliance_constraints=deps.compliance_constraints,
        integrations=deps.integrations,
    )

    full_prompt = prompt_template + "\n\n## Context:\n" + context
    logger.info("Starting grade improvement assessment", extra={"tool_name": deps.tool_name})
    agent = create_assessment_agent(model)
    result = await _run_with_retry(agent, full_prompt, deps)
    if result.output is None:
        raise RuntimeError("Assessment agent returned no output")
    return result.output


async def execute_in_house_summary(
    deps: ToolEvalDependencies,
    assessment_output: GradeImprovementOutput,
    model: str = "openai:gpt-4o",
) -> InHouseImplementationOutput:
    """Run the In-House Implementation Summary when in-house wins ≥ 6 criteria."""
    if assessment_output.in_house_wins_count < 6:
        raise ValueError(
            "In-House Implementation Summary only needed when In-House wins in 6+ criteria"
        )

    prompt_template = load_prompt_template(deps, "in_house")
    context = f"""
## Grade Improvement Assessment Results:
- Tool: {assessment_output.tool_name}
- Current Grade: {assessment_output.current_grade} ({assessment_output.current_score}/10)
- In-House Wins: {assessment_output.in_house_wins_count} criteria
- Recommendation: {assessment_output.recommendation}
"""

    full_prompt = prompt_template + "\n\n## Context:\n" + context
    logger.info("Starting in-house summary", extra={"tool_name": deps.tool_name})
    agent = create_summary_agent(model)
    result = await _run_with_retry(agent, full_prompt, deps)
    if result.output is None:
        raise RuntimeError("Summary agent returned no output")
    return result.output


async def execute_full_evaluation_workflow(
    tool_name: str,
    tool_description: str | None = None,
    deps: ToolEvalDependencies | None = None,
    model: str = "openai:gpt-4o",
) -> dict[str, Any]:
    """
    Execute the complete evaluation workflow:
    1. Tool Grading
    2. Grade Improvement Assessment (if score ≤6.0)
    3. In-House Implementation Summary (if In-House wins 6+)

    Returns results dict with optional run_metadata for observability.
    """
    start = time.perf_counter()
    metadata = RunMetadata(
        tool_name=tool_name,
        model=model,
        start_time=datetime.utcnow().isoformat() + "Z",
    )

    if deps is None:
        deps = ToolEvalDependencies(
            tool_name=tool_name,
            tool_description=tool_description,
        )

    results: dict[str, Any] = {}
    try:
        # Step 1: Tool Grading
        evaluation = await execute_tool_grading(deps, model=model)
        results["evaluation"] = evaluation

        # Step 2: Grade Improvement Assessment if score ≤ 6.0
        if evaluation.total_score <= 6.0:
            assessment = await execute_grade_improvement_assessment(
                deps, evaluation, model=model
            )
            results["assessment"] = assessment

            # Step 3: In-House Summary if in-house wins ≥ 6
            if assessment.in_house_wins_count >= 6:
                summary = await execute_in_house_summary(deps, assessment, model=model)
                results["in_house_summary"] = summary

        metadata.success = True
    except Exception:
        metadata.success = False
        raise
    finally:
        metadata.end_time = datetime.utcnow().isoformat() + "Z"
        metadata.duration_seconds = round(time.perf_counter() - start, 2)
        results["run_metadata"] = metadata.model_dump()
        logger.info(
            "Workflow completed",
            extra={
                "run_id": metadata.run_id,
                "tool_name": tool_name,
                "duration_seconds": metadata.duration_seconds,
                "success": metadata.success,
            },
        )

    return results
