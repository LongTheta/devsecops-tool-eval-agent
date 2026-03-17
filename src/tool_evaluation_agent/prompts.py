"""Prompt template loading and context building."""

from pathlib import Path

from tool_evaluation_agent.dependencies import ToolEvalDependencies

PROMPT_FILE_MAP = {
    "grading": "Tool_Grading_Prompt.md",
    "improvement": "Tool_Grade_Improvement_Assessment_Prompt.md",
    "in_house": "In_House_Implementation_Executive_Summary_Prompt.md",
}

# Repository references for evaluation context. Customize per your organization.
REPOSITORY_REFERENCES: list[str] = []


def load_prompt_template(deps: ToolEvalDependencies, prompt_type: str) -> str:
    """Load the appropriate prompt template from the file system."""
    if prompt_type not in PROMPT_FILE_MAP:
        raise ValueError(f"Unknown prompt_type: {prompt_type}")
    path = deps.prompt_templates_path / PROMPT_FILE_MAP[prompt_type]
    if not path.exists():
        return _fallback_prompt(prompt_type, deps.tool_name)
    return path.read_text(encoding="utf-8")


def build_evaluation_context(deps: ToolEvalDependencies) -> str:
    """Build context string with tool info and optional repository references."""
    parts = [
        f"Tool Name: {deps.tool_name}",
        f"Tool Description: {deps.tool_description or 'Not provided'}",
    ]
    env_parts = []
    if deps.environment:
        env_parts.append(f"Environment: {deps.environment}")
    if deps.stack:
        env_parts.append(f"Stack: {deps.stack}")
    if deps.hosting_model:
        env_parts.append(f"Hosting model: {deps.hosting_model}")
    if deps.data_sources:
        env_parts.append(f"Data sources: {deps.data_sources}")
    if deps.compliance_constraints:
        env_parts.append(f"Compliance constraints: {deps.compliance_constraints}")
    if deps.integrations:
        env_parts.append(f"Required integrations: {deps.integrations}")
    if env_parts:
        parts.extend(["", "## Environment Context:", *env_parts])
    if REPOSITORY_REFERENCES:
        parts.extend(["", "## Repository References:", *REPOSITORY_REFERENCES])
    if deps.previous_evaluation:
        parts.extend([
            "",
            "## Previous Evaluation:",
            f"Grade: {deps.previous_evaluation.get('final_grade', 'N/A')}",
            f"Score: {deps.previous_evaluation.get('total_score', 'N/A')}",
        ])
    if deps.previous_assessment:
        parts.extend([
            "",
            "## Previous Assessment:",
            f"In-House Wins: {deps.previous_assessment.get('in_house_wins_count', 'N/A')}",
        ])
    return "\n".join(parts)


def _fallback_prompt(prompt_type: str, tool_name: str) -> str:
    """Return a minimal fallback prompt when template file is missing."""
    placeholders = {"[Insert Tool Name]": tool_name}
    if prompt_type == "grading":
        base = """# Tool Grading Prompt (placeholder)

Evaluate the following DevSecOps tool using the comprehensive grading framework.

**Tool:** [Insert Tool Name]

Provide a structured evaluation with:
- Final grade (A+ to F) and total score (0-10)
- Category scores (1-10 each) with justifications for: Problem Fit, Capability Fit, Integration Fit, Data Hydration & Readiness, Security & Compliance, Operational Fit, Cost & Risk
- Data hydration assessment: readiness score, key blockers, transformation effort, correlation difficulty, timeline risk
- Verdict: ADOPT, PILOT, or REJECT
- Executive summary and full evaluation document in markdown.
"""
    elif prompt_type == "improvement":
        base = """# Grade Improvement Assessment (placeholder)

Perform gap analysis for the tool that scored below 8.5/10.

**Tool:** [Insert Tool Name]

Provide:
- Current vs target grade comparison
- Criterion-by-criterion comparison (Tool vs In-House)
- In-house wins count
- Recommendation and full assessment.
"""
    else:  # in_house
        base = """# In-House Implementation Executive Summary (placeholder)

Generate an executive-level implementation plan when in-house development is preferred.

**Tool / Project:** [Insert Tool Name]

Provide:
- Project name, total budget, timeline (months)
- Phased implementation plan
- Existing features, new features, enhancement features
- Full executive summary in markdown.
"""
    for k, v in placeholders.items():
        base = base.replace(k, v)
    return base
