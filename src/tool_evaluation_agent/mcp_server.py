"""MCP server for DevSecOps tool evaluation. Exposes evaluate_tool and compare_tools."""

import json
from datetime import datetime
from pathlib import Path

from dotenv import load_dotenv

from tool_evaluation_agent.dependencies import ToolEvalDependencies
from tool_evaluation_agent.security import (
    resolve_output_directory,
    safe_evaluation_id,
    validate_compare_tools,
    validate_model,
    validate_tool_description,
    validate_tool_descriptions,
    validate_tool_name,
)
from tool_evaluation_agent.workflow import execute_full_evaluation_workflow

load_dotenv()

try:
    from fastmcp import FastMCP
except ImportError as e:
    raise ImportError(
        "fastmcp is required for the MCP server. Install with: uv add fastmcp"
    ) from e

mcp = FastMCP(
    "DevSecOps Tool Evaluator",
    instructions="Evaluate and compare DevSecOps tools for CI/CD and pipeline adoption decisions",
)


def _serialize_results(results: dict) -> str:
    """Serialize workflow results to JSON string."""
    serialized: dict = {}
    if "evaluation" in results:
        serialized["evaluation"] = results["evaluation"].model_dump()
    if "assessment" in results:
        serialized["assessment"] = results["assessment"].model_dump()
    if "in_house_summary" in results:
        serialized["in_house_summary"] = results["in_house_summary"].model_dump()
    if "run_metadata" in results:
        serialized["run_metadata"] = results["run_metadata"]
    return json.dumps(serialized, indent=2)


async def _run_evaluation(
    tool_name: str,
    tool_description: str | None,
    output_dir: Path,
    model: str,
) -> tuple[dict, Path, str]:
    """Run evaluation and return (results, output_path, evaluation_id)."""
    deps = ToolEvalDependencies(
        tool_name=tool_name,
        tool_description=tool_description,
        output_directory=output_dir,
    )

    results = await execute_full_evaluation_workflow(
        tool_name=tool_name,
        tool_description=tool_description,
        deps=deps,
        model=model,
    )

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
        meta = dict(results["run_metadata"])
        meta["evaluation_id"] = evaluation_id
        meta["output_path"] = str(output_path)
        (output_path / "metadata.json").write_text(
            json.dumps(meta, indent=2),
            encoding="utf-8",
        )

    return results, output_path, evaluation_id


@mcp.tool(
    description="Evaluate a DevSecOps tool using the full workflow: grading, gap analysis (if score ≤6), and in-house summary (if in-house wins 6+ criteria). Returns structured evaluation results.",
)
async def evaluate_tool(
    tool_name: str,
    tool_description: str | None = None,
    output_directory: str | None = None,
    model: str = "openai:gpt-4o",
) -> str:
    """
    Evaluate a single DevSecOps tool.

    Args:
        tool_name: Name of the tool to evaluate (e.g., 'Sonatype Nexus Repository').
        tool_description: Optional description of the tool and its purpose.
        output_directory: Optional path for evaluation artifacts (default: evaluations).
        model: LLM model to use (default: openai:gpt-4o).
    """
    tool_name = validate_tool_name(tool_name)
    tool_description = validate_tool_description(tool_description)
    model = validate_model(model)

    base = Path.cwd()
    output_dir = resolve_output_directory(
        output_directory,
        base=base,
        default=base / "evaluations",
    )

    results, output_path, evaluation_id = await _run_evaluation(
        tool_name, tool_description, output_dir, model
    )

    return json.dumps(
        {
            "evaluation_id": evaluation_id,
            "status": "completed",
            "output_path": str(output_path),
            "results": json.loads(_serialize_results(results)),
        },
        indent=2,
    )


@mcp.tool(
    description="Compare multiple DevSecOps tools by evaluating each and returning side-by-side results. Useful for adoption decisions.",
)
async def compare_tools(
    tool_names: list[str],
    tool_descriptions: dict[str, str] | None = None,
    output_directory: str | None = None,
    model: str = "openai:gpt-4o",
) -> str:
    """
    Compare multiple tools by running the full evaluation workflow for each.

    Args:
        tool_names: List of tool names to evaluate (e.g., ['Trivy', 'Snyk', 'Grype']).
        tool_descriptions: Optional dict mapping tool_name -> description.
        output_directory: Optional path for evaluation artifacts (default: evaluations).
        model: LLM model to use (default: openai:gpt-4o).
    """
    tool_names = validate_compare_tools(tool_names)
    tool_descriptions = validate_tool_descriptions(tool_descriptions)
    model = validate_model(model)

    base = Path.cwd()
    output_dir = resolve_output_directory(
        output_directory,
        base=base,
        default=base / "evaluations",
    )

    comparisons: list[dict] = []

    for tool_name in tool_names:
        desc = tool_descriptions.get(tool_name)
        results, output_path, evaluation_id = await _run_evaluation(
            tool_name, desc, output_dir, model
        )
        comparisons.append(
            {
                "tool_name": tool_name,
                "evaluation_id": evaluation_id,
                "output_path": str(output_path),
                "results": json.loads(_serialize_results(results)),
            }
        )

    return json.dumps(
        {
            "status": "completed",
            "comparisons": comparisons,
        },
        indent=2,
    )


def main() -> None:
    """Run the MCP server over stdio (for Cursor and other MCP clients)."""
    mcp.run(transport="stdio")


if __name__ == "__main__":
    main()
