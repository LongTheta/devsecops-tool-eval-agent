# Contributing

Thanks for your interest in the DevSecOps Tool Evaluation Agent. This guide helps you get started.

## Project Purpose

This repo is an **AI-assisted engineering evaluation framework for tools, pipelines, and compliance-aware platform decisions.** It provides structured evaluation workflows, Cursor skills, and prompts for tool adoption, pipeline auditing, compliance mapping, and supply chain review.

## Repo Structure

```
devsecops-tool-eval-agent/
├── .cursor/           # MCP config, rules
├── docs/               # Alignment, deployment, setup
├── examples/           # Sample reports
├── prompts/            # Prompt templates (config in Git)
├── skills/             # Cursor skills (copy to ~/.cursor/skills/)
├── src/tool_evaluation_agent/
│   ├── agent.py       # Pydantic AI agents
│   ├── api.py         # FastAPI
│   ├── config.py      # Env config
│   ├── dependencies.py
│   ├── history.py     # List evaluations
│   ├── models.py
│   ├── presets.py     # Evaluation presets
│   ├── prompts.py
│   ├── security.py
│   ├── workflow.py
│   └── mcp_server.py
└── tests/
```

## Local Setup

1. Clone the repo and enter the directory.
2. Install dependencies: `uv sync` (or `pip install -e .`).
3. Install dev deps: `uv sync --extra dev`.
4. Copy `.env.example` to `.env` and set `OPENAI_API_KEY`.

## Running Tests

```bash
uv run pytest tests/ -v
# or: pytest tests/ -v
```

Tests cover models, config, security validation, and prompt loading. CI runs on push and PR.

## Adding a New Skill

1. Create `skills/<skill-name>/` with:
   - `SKILL.md` — YAML frontmatter (`name`, `description`), when to use, evaluation areas, output structure
   - `prompt-template.md` — Invocation template with placeholders
   - `reference.md` — Criteria reference (optional)
2. Follow the structure of `skills/pipeline-auditor/` or `skills/compliance-control-mapper/`.
3. Update `skills/README.md` with the new skill.
4. Update `docs/CURSOR-SETUP.md` and `docs/SKILLS-AND-COMPETENCIES.md`.

## Updating Prompts or Docs

- **Prompts:** Edit files in `prompts/`. Do not add substantial prompt text inline in code. See `docs/GITOPS-ALIGNMENT.md`.
- **Docs:** Edit `docs/*.md`. Keep `docs/IMPLEMENTATION-SUMMARY.md` in sync when adding features.
- **README:** Update when adding capabilities, API endpoints, or setup steps.

## Coding and Documentation Expectations

- Use type hints where practical.
- Keep functions focused; avoid large inline blocks.
- Document public APIs with docstrings.
- Follow existing patterns (e.g., `ToolEvalDependencies`, `RunMetadata`).
- No secrets in code or prompts; use `.env` or env vars.

## Pull Request Expectations

- Run tests before submitting: `uv run pytest tests/ -v`.
- Keep PRs focused; avoid unrelated changes.
- Update docs if behavior or setup changes.
- For new skills or prompts, ensure structure matches existing ones.

## Proposing New Evaluation Dimensions or Presets

1. **Dimensions:** Propose in an issue or PR. Include: dimension name, what to assess, how it fits the 7-category model (or if it extends it).
2. **Presets:** Add to `src/tool_evaluation_agent/presets.py`. Include: `environment`, `compliance_constraints`, `integrations`, `data_sources`, `hosting_model` as relevant. Document in README and `CONTRIBUTING.md`.
