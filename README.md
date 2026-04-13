# DevSecOps Tool Evaluation Agent

[![CI](https://github.com/your-org/devsecops-tool-eval-agent/actions/workflows/ci.yml/badge.svg)](https://github.com/your-org/devsecops-tool-eval-agent/actions/workflows/ci.yml)
<!-- Replace your-org with your GitHub org when the repo is on GitHub -->
[![Python 3.10+](https://img.shields.io/badge/python-3.10+-blue.svg)](https://www.python.org/downloads/)

**An AI-assisted engineering evaluation framework for tools, pipelines, and compliance-aware platform decisions.**

Built with [Pydantic AI](https://ai.pydantic.dev/). Usable via API, MCP (e.g. Claude Desktop, VS Code MCP), or Python. Supports enterprise and regulated environments.

---

## Quick Start

Get a basic evaluation running in under 2 minutes:

```bash
# 1. Install
uv sync
cp .env.example .env
# Edit .env and set OPENAI_API_KEY

# 2. Run a basic evaluation (Python)
uv run python -c "
import asyncio
from tool_evaluation_agent import execute_full_evaluation_workflow

async def main():
    r = await execute_full_evaluation_workflow(tool_name='Trivy', tool_description='Container scanner')
    print('Verdict:', r['evaluation'].verdict, '| Score:', r['evaluation'].total_score)

asyncio.run(main())
"
```

**Output:** Results in memory. When using the API or MCP, artifacts are written to `evaluations/<tool>_<timestamp>/` (evaluation.md, metadata.json).

**Next:** See [examples/](examples/) for sample reports. Run the API with `uv run uvicorn tool_evaluation_agent.api:app --reload` and `curl -X POST http://localhost:8000/api/v1/evaluate -H "Content-Type: application/json" -d '{"tool_name":"Trivy"}'`.

---

## Why This Exists

Teams adopt tools and pipelines without structured evaluation. The result: integration surprises, security gaps, compliance drift, and data readiness issues that surface late.

This framework provides:

- **Structured tool evaluation** — Grade tools on 7 dimensions (Problem Fit, Capability Fit, Integration Fit, Data Hydration, Security, Operational Fit, Cost & Risk) with a clear verdict and next steps.
- **Pipeline auditing** — Evaluate CI/CD pipelines, GitOps configs, and deployment workflows for security and compliance.
- **Compliance mapping** — Map capabilities to NIST 800-53 control families for FedRAMP/FISMA-oriented analysis.
- **Supply chain review** — SBOM, provenance, attestation, and signing posture via SBOM/Provenance Reviewer skill.
- **Decision support** — ADOPT, PILOT, or REJECT with evidence, not gut feel.

---

## What Problems It Solves

| Problem | How This Helps |
|---------|----------------|
| **"Will this tool actually work in our environment?"** | Structured evaluation of Integration Fit, Data Hydration, and Operational Fit. |
| **"What's the compliance posture?"** | Security & Compliance category, FedRAMP prompt, Compliance Control Mapper. |
| **"Is our pipeline secure?"** | Pipeline Auditor skill evaluates secrets, provenance, promotion controls, drift. |
| **"What controls does this address?"** | Compliance Control Map and prompt map capabilities to NIST 800-53. |
| **"Build vs buy?"** | Gap analysis when score ≤6; in-house summary when in-house wins 6+ criteria. |

---

## Main Capabilities

### 1. Tool Evaluation Workflow

| Step | Trigger | Output |
|------|---------|--------|
| **Grading** | Always | Grade (A+–F), score (0–10), 7 category scores, Data Hydration assessment, verdict |
| **Gap analysis** | Score ≤6.0 | Tool vs In-House comparison, in-house wins count, recommendation |
| **In-house summary** | In-house wins ≥6 | Executive implementation plan (budget, timeline, phases) |

### 2. Evaluation Dimensions

| Dimension | What It Covers |
|-----------|----------------|
| **Problem Fit** | Does it solve the actual problem? Point solution vs platform? |
| **Capability Fit** | Core features, API/CLI/MCP support, automation |
| **Integration Fit** | Ease of connecting to GitLab, Argo CD, Kubernetes, Grafana, Prometheus, IdP, secrets |
| **Data Hydration & Readiness** | Data availability, quality, transformation effort, AI readiness |
| **Security & Compliance** | RBAC, secrets, audit logging, supply chain, NIST/FedRAMP/FISMA |
| **Operational Fit** | Maintenance burden, documentation, day-2 ops, learning curve |
| **Cost & Risk** | Licensing, lock-in, migration effort, sustainability |

### 3. Skills and Prompts

| Component | Purpose |
|-----------|---------|
| **Tool Evaluator** | Ad-hoc adoption evaluation (agent skill) |
| **Security Evaluator** | Security-focused evaluation (agent skill) |
| **Pipeline Auditor** | CI/CD and GitOps pipeline audit (agent skill) |
| **Compliance Control Mapper** | Map to NIST 800-53 (agent skill + prompt) |
| **SBOM / Provenance Reviewer** | Supply chain posture: SBOM, attestation, signing (agent skill) |
| **FedRAMP/NIST prompt** | Compliance-specific evaluation (prompt) |

### 4. Supply Chain Security

The [SBOM / Provenance Reviewer](skills/sbom-provenance-reviewer/) skill evaluates software supply chain posture for pipelines, images, builds, and dependencies. It assesses SBOM presence and completeness, provenance and attestation, signing and verification, dependency traceability, registry trust, and supply chain gaps. See [skills/sbom-provenance-reviewer/](skills/sbom-provenance-reviewer/) for the skill and [docs/NEXT-STEPS.md](docs/NEXT-STEPS.md) for planned supply chain capabilities (OTel observability, FedRAMP integration, optional SBOM MCP tool).

---

## Architecture

```
┌─────────────────────────────────────────────────────────────────┐
│  API / MCP / Python                                              │
└────────────────────────────┬────────────────────────────────────┘
                             │
                             ▼
┌─────────────────────────────────────────────────────────────────┐
│  Workflow (execute_full_evaluation_workflow)                      │
│  Grading → Assessment (if ≤6) → In-House Summary (if wins ≥6)    │
└────────────────────────────┬────────────────────────────────────┘
                             │
                             ▼
┌─────────────────────────────────────────────────────────────────┐
│  Pydantic AI Agents + Prompts (prompts/*.md)                     │
│  Config in Git • Traceable outputs • Artifacts in evaluations/    │
└─────────────────────────────────────────────────────────────────┘
```

---

## Example Inputs and Outputs

### Input (API)

```json
{
  "tool_name": "Sonatype Nexus Repository",
  "tool_description": "Artifact repository manager for Maven, npm, PyPI"
}
```

### Output (summary)

```json
{
  "evaluation": {
    "tool_name": "Sonatype Nexus Repository",
    "final_grade": "B+",
    "total_score": 8.2,
    "verdict": "ADOPT",
    "category_scores": [
      {"category": "Problem Fit", "score": 9.0, "justification": "..."},
      {"category": "Data Hydration & Readiness", "score": 7.5, "justification": "..."}
    ],
    "data_hydration_assessment": {
      "readiness_score": 7.5,
      "key_blockers": [],
      "transformation_effort": "Low",
      "correlation_difficulty": "Low",
      "timeline_risk": "Low"
    }
  }
}
```

### Python (full workflow)

```python
import asyncio
from tool_evaluation_agent import execute_full_evaluation_workflow

async def main():
    results = await execute_full_evaluation_workflow(
        tool_name="Sonatype Nexus Repository",
        tool_description="Artifact repository manager for Maven, npm, PyPI",
    )
    eval_ = results["evaluation"]
    print(f"Verdict: {eval_.verdict} | Score: {eval_.total_score}/10")
    if "run_metadata" in results:
        print(f"Run ID: {results['run_metadata']['run_id']} | Duration: {results['run_metadata']['duration_seconds']}s")
    if "assessment" in results:
        print("Gap analysis:", results["assessment"].recommendation)

asyncio.run(main())
```

### Sample Reports

See [examples/](examples/) for full sample outputs:

- [Tool evaluation](examples/tool-evaluation-example.md) — 7-category grading, Data Hydration, verdict
- [Pipeline audit](examples/pipeline-audit-example.md) — Strengths, risks, compliance, remediations
- [Compliance mapping](examples/compliance-mapping-example.md) — NIST 800-53 control family mapping

### Real Tool Evaluations

The framework has been applied to established and emerging platform tools. These examples show how the evaluation dimensions, skills, and prompts produce practical adoption guidance:

| Tool | Type | Verdict | Example |
|------|------|---------|---------|
| **Argo CD** | GitOps CD | ADOPT | [Evaluation](examples/argo-cd-tool-evaluation.md) · [GitOps review](examples/argo-cd-gitops-review.md) |
| **Dagger** | Pipeline-as-code | PILOT | [Evaluation](examples/dagger-tool-evaluation.md) |
| **Go** | Language / tooling | ADOPT | [Evaluation](examples/go-tool-evaluation.md) |
| **Kratix** | Platform-as-code | PILOT | [Evaluation](examples/kratix-tool-evaluation.md) |
| **CUE** | Config language | PILOT | [Evaluation](examples/cue-tool-evaluation.md) |
| **OpenFeature** | Feature flags | PILOT | [Evaluation](examples/openfeature-tool-evaluation.md) |
| **Radius** | App platform | PILOT | [Evaluation](examples/radius-tool-evaluation.md) |
| **Flux** | GitOps CD | ADOPT | [Evaluation](examples/flux-tool-evaluation.md) |
| **Crossplane** | Infrastructure | ADOPT | [Evaluation](examples/crossplane-tool-evaluation.md) |
| **Tekton** | K8s CI | PILOT | [Evaluation](examples/tekton-tool-evaluation.md) |
| **Trivy** | Supply chain | ADOPT | [Evaluation](examples/tool-evaluation-example.md) · [Supply chain](examples/trivy-supply-chain-review.md) |

**Why these examples matter:** They demonstrate the framework on real tools—established (Argo CD, Go) and emerging (Kratix, CUE, OpenFeature, Radius). Each evaluation includes scorecard, hydration/compliance considerations, and a clear recommendation. The [comparison matrix](examples/tool-comparison-matrix.md) shows how tools differ by role, maturity, and platform stack fit.

**In 2 minutes:** Read one ADOPT (e.g., [Argo CD](examples/argo-cd-tool-evaluation.md)) and one PILOT (e.g., [Dagger](examples/dagger-tool-evaluation.md)) to see how the framework distinguishes strong fit from pilot-first. Then skim the [comparison matrix](examples/tool-comparison-matrix.md) to see how tools map to platform layers.

---

## Observability

Each evaluation run produces lightweight metadata (stored in `evaluations/<id>/metadata.json` and in API/MCP responses):

| Field | Description |
|-------|-------------|
| `run_id` | UUID for the run |
| `start_time` / `end_time` | ISO 8601 timestamps |
| `duration_seconds` | Wall-clock duration |
| `model` | LLM model used |
| `success` | Whether the run completed successfully |
| `tool_name` | Tool evaluated |
| `evaluation_id` | Directory name (tool_YYYYMMDD_HHMMSS) |
| `output_path` | Path to evaluation artifacts |

---

## Evaluation Presets

Pre-fill environment context for common scenarios. Use `preset` in the API request:

| Preset | Environment | Use case |
|--------|-------------|----------|
| `fedramp_moderate` | FedRAMP Moderate | Federal / regulated |
| `enterprise_internal` | Enterprise internal | SOC2, internal policy |
| `gitops_platform` | Platform / GitOps | Argo CD, Flux, Kubernetes |

```bash
curl -X POST http://localhost:8000/api/v1/evaluate \
  -H "Content-Type: application/json" \
  -d '{"tool_name": "Argo CD", "preset": "fedramp_moderate"}'
```

List presets: `GET /api/v1/presets`  
List evaluations: `GET /api/v1/evaluations?tool_name=Trivy&limit=20`

---

## End-to-End Workflow

Typical flow from tool → pipeline → compliance → recommendation:

1. **Evaluate tool** — `evaluate_tool` or API with `preset: fedramp_moderate`
2. **Audit pipeline** — Use Pipeline Auditor skill on `.gitlab-ci.yml` or workflow config
3. **Map controls** — Use Compliance Control Mapper skill or prompt on tool + pipeline
4. **Review supply chain** — Use SBOM/Provenance Reviewer skill on build pipeline
5. **Recommend** — Combine verdicts; document mitigations; proceed or pilot

---

## Setup

### Requirements

- Python 3.10+
- OpenAI API key (or another model via Pydantic AI)

### Install

```bash
cd devsecops-tool-eval-agent
uv sync
# or: pip install -e .
```

### Configure

```bash
cp .env.example .env
# Edit .env with OPENAI_API_KEY
```

| Variable | Required | Description |
|----------|----------|-------------|
| `OPENAI_API_KEY` | Yes | LLM API key |
| `API_KEY` | No | If set, API requires `X-API-Key` header |
| `PROMPT_TEMPLATES_PATH` | No | Path to prompts (default: `prompts`) |
| `OUTPUT_DIRECTORY` | No | Path for evaluation artifacts (default: `evaluations`) |
| `DEFAULT_MODEL` | No | Model override (default: `openai:gpt-4o`) |

---

## Usage

### API

```bash
uv run uvicorn tool_evaluation_agent.api:app --reload
```

```bash
curl -X POST http://localhost:8000/api/v1/evaluate \
  -H "Content-Type: application/json" \
  -d '{"tool_name": "Trivy", "tool_description": "Container scanner"}'
```

### MCP (Claude Desktop / VS Code / other clients)

The MCP server exposes `evaluate_tool` and `compare_tools` over stdio. Add a server entry in your MCP client configuration that runs:

```bash
uv run python -m tool_evaluation_agent.mcp_server
```

Reload the client after changing MCP settings. Paths and JSON format depend on the client (see its documentation).

### Skills

Copy skills from `skills/` to your user skills directory (for example `~/.agent/skills/`):

```bash
mkdir -p ~/.agent/skills
cp -r skills/pipeline-auditor ~/.agent/skills/
cp -r skills/compliance-control-mapper ~/.agent/skills/
cp -r skills/sbom-provenance-reviewer ~/.agent/skills/
```

See [skills/README.md](skills/README.md) for installation and [docs/IDE-SETUP.md](docs/IDE-SETUP.md) for how skills fit with MCP and project practices.

---

## Project Layout

```
devsecops-tool-eval-agent/
├── docs/
│   ├── GITOPS-ALIGNMENT.md         # GitOps alignment
│   ├── DEPLOYMENT.md               # K8s deployment
│   ├── IDE-SETUP.md                # Skills and MCP usage notes
│   ├── SKILLS-AND-COMPETENCIES.md  # Competency model
│   └── COMPLIANCE-CONTROL-MAP.md   # NIST 800-53 mapping
├── examples/                       # Sample reports
│   ├── tool-evaluation-example.md
│   ├── pipeline-audit-example.md
│   └── compliance-mapping-example.md
├── prompts/                        # Prompt templates (config in Git)
│   ├── Tool_Grading_Prompt.md
│   ├── Tool_Grade_Improvement_Assessment_Prompt.md
│   ├── In_House_Implementation_Executive_Summary_Prompt.md
│   ├── FedRAMP_NIST_FISMA_Compliance_Evaluation_Prompt.md
│   └── Compliance_Control_Mapper_Prompt.md
├── skills/                         # Agent skills (copy to user skills dir)
│   ├── README.md
│   ├── pipeline-auditor/
│   ├── compliance-control-mapper/
│   └── sbom-provenance-reviewer/
└── src/tool_evaluation_agent/
    ├── agent.py         # Pydantic AI agents
    ├── api.py           # FastAPI app
    ├── config.py        # Config from env
    ├── dependencies.py  # ToolEvalDependencies
    ├── presets.py       # Evaluation presets
    ├── history.py       # List evaluations
    ├── models.py        # Output models
    ├── prompts.py       # Template loading
    ├── security.py      # Input validation
    ├── workflow.py      # Orchestration
    └── mcp_server.py    # MCP
```

---

## Roadmap

| Phase | Status |
|-------|--------|
| Foundation (tool grading, API, MCP) | Done |
| 7-category evaluation, Data Hydration | Done |
| Pipeline Auditor, Compliance Control Mapper | Done |
| Environment-aware context, retries, logging | Done |
| SBOM / Provenance Reviewer skill | Done |
| Lightweight observability (run metadata) | Done |
| Evaluation presets, history, sample reports | Done |
| Full OTel / Logfire | Planned |

---

## GitOps / Compliance

- **Config in Git** — Prompts under `prompts/` are version-controlled.
- **Traceability** — Each run produces `evaluation_id` and artifacts under `evaluations/<id>/`.
- **Secrets** — API keys in `.env` or cluster Secrets, not in repo.

See [docs/GITOPS-ALIGNMENT.md](docs/GITOPS-ALIGNMENT.md) and [docs/DEPLOYMENT.md](docs/DEPLOYMENT.md).

---

## Contributing

See [CONTRIBUTING.md](CONTRIBUTING.md) for setup, adding skills, and PR expectations.

---

## License

Internal / per your organization.
