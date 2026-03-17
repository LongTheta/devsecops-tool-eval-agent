"""FastAPI integration for DevSecOps tool evaluation."""

import json
import logging
import os
from datetime import datetime
from pathlib import Path
from typing import Annotated, Any

from fastapi import Depends, FastAPI, HTTPException, Header
from pydantic import BaseModel, Field

from tool_evaluation_agent.dependencies import ToolEvalDependencies
from tool_evaluation_agent.presets import get_preset
from tool_evaluation_agent.security import (
    resolve_output_directory,
    safe_evaluation_id,
    validate_tool_description,
    validate_tool_name,
)
from tool_evaluation_agent.workflow import execute_full_evaluation_workflow

logger = logging.getLogger(__name__)

app = FastAPI(
    title="DevSecOps Tool Evaluation Agent API",
    description="Evaluate DevSecOps tools for CI/CD and pipeline adoption decisions",
    version="0.1.0",
)


def _require_api_key(
    x_api_key: Annotated[str | None, Header(alias="X-API-Key")] = None,
) -> None:
    """Dependency: require API key if API_KEY env is set."""
    api_key = os.environ.get("API_KEY")
    if api_key:
        if not x_api_key or x_api_key != api_key:
            raise HTTPException(status_code=401, detail="Invalid or missing API key")


class ToolEvaluationRequest(BaseModel):
    """Request body for tool evaluation."""

    tool_name: str = Field(..., min_length=1, max_length=256)
    tool_description: str | None = Field(None, max_length=2000)
    output_directory: str | None = None
    # Optional preset: fedramp_moderate | enterprise_internal | gitops_platform
    preset: str | None = Field(None, max_length=64)
    # Optional environment context for richer evaluation (overrides preset if set)
    environment: str | None = Field(None, max_length=512)
    stack: str | None = Field(None, max_length=512)
    hosting_model: str | None = Field(None, max_length=256)
    data_sources: str | None = Field(None, max_length=512)
    compliance_constraints: str | None = Field(None, max_length=512)
    integrations: str | None = Field(None, max_length=512)


class ToolEvaluationResponse(BaseModel):
    """Response for tool evaluation."""

    evaluation_id: str
    status: str
    results: dict[str, Any]


def _safe_error_detail(exc: Exception) -> str:
    """Return a safe error message for clients (no stack traces or internal details)."""
    if isinstance(exc, (ValueError, PermissionError)):
        return str(exc)
    logger.exception("Evaluation failed")
    return "An internal error occurred. Please try again later."


@app.post("/api/v1/evaluate", response_model=ToolEvaluationResponse)
async def evaluate_tool(
    request: ToolEvaluationRequest,
    _: Annotated[None, Depends(_require_api_key)],
) -> ToolEvaluationResponse:
    """
    Evaluate a DevSecOps tool using the full workflow:
    1. Tool Grading
    2. Grade Improvement Assessment (if score ≤6.0)
    3. In-House Implementation Summary (if in-house wins 6+)
    """
    try:
        tool_name = validate_tool_name(request.tool_name)
        tool_description = validate_tool_description(request.tool_description)

        base = Path.cwd()
        default_output = base / "evaluations"
        output_dir = resolve_output_directory(
            request.output_directory,
            base=base,
            default=default_output,
        )

        # Apply preset if specified; explicit request fields override preset
        env_ctx: dict[str, str | None] = {}
        if request.preset:
            preset = get_preset(request.preset)
            if preset:
                env_ctx = dict(preset)
        env_ctx.update(
            {
                k: v
                for k, v in {
                    "environment": request.environment,
                    "stack": request.stack,
                    "hosting_model": request.hosting_model,
                    "data_sources": request.data_sources,
                    "compliance_constraints": request.compliance_constraints,
                    "integrations": request.integrations,
                }.items()
                if v is not None
            }
        )

        deps = ToolEvalDependencies(
            tool_name=tool_name,
            tool_description=tool_description,
            gitlab_token=os.environ.get("GITLAB_TOKEN"),
            output_directory=output_dir,
            **env_ctx,
        )

        results = await execute_full_evaluation_workflow(
            tool_name=tool_name,
            tool_description=tool_description,
            deps=deps,
        )

        serialized: dict[str, Any] = {}
        if "evaluation" in results:
            serialized["evaluation"] = results["evaluation"].model_dump()
        if "assessment" in results:
            serialized["assessment"] = results["assessment"].model_dump()
        if "in_house_summary" in results:
            serialized["in_house_summary"] = results["in_house_summary"].model_dump()

        evaluation_id = (
            f"{safe_evaluation_id(tool_name)}_{datetime.now().strftime('%Y%m%d_%H%M%S')}"
        )
        output_path = output_dir / evaluation_id
        output_path.mkdir(parents=True, exist_ok=True)

        if "evaluation" in results:
            (output_path / "evaluation.md").write_text(
                results["evaluation"].full_evaluation or "",
                encoding="utf-8",
            )
        if "assessment" in results:
            (output_path / "assessment.md").write_text(
                results["assessment"].full_assessment or "",
                encoding="utf-8",
            )
        if "in_house_summary" in results:
            (output_path / "summary.md").write_text(
                results["in_house_summary"].full_summary or "",
                encoding="utf-8",
            )

        # Write run metadata for observability
        if "run_metadata" in results:
            meta = results["run_metadata"].copy()
            meta["evaluation_id"] = evaluation_id
            meta["output_path"] = str(output_path)
            (output_path / "metadata.json").write_text(
                json.dumps(meta, indent=2),
                encoding="utf-8",
            )
            serialized["run_metadata"] = meta

        return ToolEvaluationResponse(
            evaluation_id=evaluation_id,
            status="completed",
            results=serialized,
        )
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=_safe_error_detail(e),
        ) from e


@app.get("/api/v1/health")
async def health_check() -> dict[str, str]:
    """Health check endpoint (no auth required)."""
    return {"status": "healthy", "agent": "tool_evaluation_agent"}


@app.get("/api/v1/presets")
async def list_presets() -> dict[str, list[str]]:
    """List available evaluation presets."""
    from tool_evaluation_agent.presets import list_presets as _list_presets
    return {"presets": _list_presets()}


@app.get("/api/v1/evaluations")
async def list_evaluations(
    tool_name: str | None = None,
    limit: int = 50,
) -> dict[str, Any]:
    """List evaluation runs from the output directory."""
    from tool_evaluation_agent.config import get_output_directory
    from tool_evaluation_agent.history import list_evaluations as _list_evaluations
    out_dir = get_output_directory()
    if not out_dir.is_absolute():
        out_dir = Path.cwd() / out_dir
    entries = _list_evaluations(
        output_directory=out_dir,
        tool_name_filter=tool_name,
        limit=limit,
    )
    return {"evaluations": entries}
