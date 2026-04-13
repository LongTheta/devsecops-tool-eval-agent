# DevSecOps with AI: Skills and Competencies

This document defines the competency areas this project develops and how its components map to them. Use it to guide learning, prioritize features, and align skills with project goals.

---

## 1. Competency Model: DevSecOps + AI

| Competency Area | What You Build | Project Components |
|-----------------|----------------|--------------------|
| **Tool evaluation** | Structured assessment of tools for adoption (fit, risk, ops burden) | MCP `evaluate_tool`/`compare_tools`, Tool Grading prompt, Tool Evaluator skill |
| **Security assessment** | Security-first evaluation of tools, architectures, and workflows | Security Evaluator skill, FedRAMP/NIST/FISMA prompt |
| **Compliance mapping** | Mapping tools to controls (NIST 800-53, FedRAMP, FISMA) | FedRAMP prompt, Security Evaluator (regulated variant) |
| **AI-assisted workflows** | Prompt engineering, agent orchestration, MCP integration | Pydantic AI agents, MCP server, optional agent skills |
| **GitOps practices** | Config-in-Git, traceability, secrets separation | GitOps rule, prompts in repo, evaluation artifacts |
| **Data readiness** | Assessing whether tools can operate on real-world data | Tool Evaluator (Data Hydration & Readiness) |
| **Gap analysis** | Comparing tool vs in-house; identifying improvement paths | Grade Improvement prompt, workflow |
| **Decision support** | Adopt / pilot / reject with evidence and next steps | All evaluation outputs, verdicts, recommendations |

---

## 2. Skills We Are Developing

### Current Skills (Implemented)

| Skill | Type | Purpose |
|-------|------|---------|
| **Tool Evaluator** | Agent skill | Ad-hoc adoption evaluation: problem fit, capability, integration, data hydration, security, ops, cost. |
| **Security Evaluator** | Agent skill | Security-focused evaluation: threats, mitigations, FedRAMP/NIST/FISMA. |
| **GitOps Practices** | Documented practices | Enforces config-in-Git, secrets separation, traceability when editing this repo (see GITOPS-ALIGNMENT.md). |
| **Tool Grading Agent** | MCP/API | Structured grading workflow (grade, verdict, artifacts) via Pydantic AI. |
| **Grade Improvement Agent** | MCP/API | Gap analysis when tool scores ≤6.0. |
| **In-House Summary Agent** | MCP/API | Executive summary when in-house wins 6+ criteria. |
| **FedRAMP/NIST Evaluator** | Prompt + skill variant | Compliance-specific evaluation for federal environments. |

### Planned / Candidate Skills

| Skill | Purpose | Priority |
|-------|---------|----------|
| **Pipeline Auditor** | Evaluate CI/CD pipelines, GitOps workflows, or Argo CD/Flux configs for security and best practices | Done (skills/pipeline-auditor/) |
| **Compliance Control Mapper** | Map tool capabilities to NIST 800-53 controls; generate control matrices | Done (skills/compliance-control-mapper/) |
| **SBOM / Provenance Reviewer** | Assess supply chain posture, SBOM completeness, attestation | Done (skills/sbom-provenance-reviewer/) |
| **Integration Burden Assessor** | Estimate integration effort for specific stacks (e.g., GitLab + Argo CD + Vault) | Medium |
| **Data Hydration Checklist** | Standalone checklist for data availability, quality, and AI-readiness before tool adoption | Medium |

---

## 3. How to Improve

### Alignment

| Gap | Action | Status |
|-----|--------|--------|
| **Tool Grading prompt is generic** | Align `prompts/Tool_Grading_Prompt.md` with Tool Evaluator categories (Problem Fit, Capability Fit, Integration Fit, Data Hydration, Security, Operational, Cost). Add explicit category list and scoring guidance. | Done |
| **Data hydration only in skill** | Add Data Hydration as a category in Tool Grading prompt and models. | Done |
| **Skills live outside repo** | Document skill contents in `docs/` or add `skills/` as reference copies so contributors see the full picture. | In progress (docs/IDE-SETUP.md) |
| **No pipeline/CI-CD evaluation** | Add a prompt for pipeline evaluation; consider a Pipeline Auditor skill. | Planned |

### Expansion

| Area | Suggestion |
|------|------------|
| **Observability** | Add Logfire or OTel for evaluation runs; track prompt tokens, latency, errors. |
| **Retries** | Add retry logic for LLM calls in workflow. |
| **Platform integration** | GitLab API, Jira, or ticketing for evaluation requests and results. |
| **Evaluation history** | Query past evaluations by tool name or date; support trend analysis. |
| **Skill versioning** | Version skills (e.g., in SKILL.md frontmatter) so docs can reference "Tool Evaluator v2". |

### Learning Path

1. **Use the MCP tools** — Run `evaluate_tool` and `compare_tools` to see structured outputs.
2. **Customize prompts** — Replace placeholders in `prompts/` with your org’s criteria.
3. **Use agent skills** — With skills installed, ask your assistant to evaluate a tool; observe Tool Evaluator and Security Evaluator behavior.
4. **Add a new prompt** — Create a prompt for a new evaluation type (e.g., pipeline audit).
5. **Add a new skill** — Create an agent skill for a focused competency (e.g., SBOM Reviewer).
6. **Contribute** — Extend models, add MCP tools, or document new competencies.

---

## 4. Positioning: DevSecOps with AI

**What this project is:**
- A DevSecOps tool evaluation platform that uses AI (LLMs, agents, MCP) to produce structured, auditable assessments.
- A learning environment for building skills in: tool evaluation, security assessment, compliance mapping, and AI-assisted workflows.

**What this project is not:**
- A general-purpose AI chatbot.
- A replacement for human decision-making; it supports decisions with evidence and structure.
- A security scanner (e.g., SAST/DAST); it evaluates tools and designs, not running code.

**Key differentiators:**
- **Structured outputs** — Pydantic models, not free-form text.
- **GitOps-aligned** — Prompts in Git, traceable artifacts, secrets separation.
- **AI-assisted workflows** — MCP tools plus optional skills for structured chat evaluations.
- **Compliance-aware** — FedRAMP, NIST, FISMA prompts and skill variants.
