# IDE setup: skills and conventions

This project works with MCP tools, optional project rules, and companion skills for tool evaluation workflows. This document describes those conventions and where skills typically live.

For the DevSecOps + AI competency model, skill roadmap, and improvement guide, see **[SKILLS-AND-COMPETENCIES.md](SKILLS-AND-COMPETENCIES.md)**.

---

## 1. Project practices

When editing this repository, follow the GitOps-oriented practices documented in **[GITOPS-ALIGNMENT.md](GITOPS-ALIGNMENT.md)** and **[DEPLOYMENT.md](DEPLOYMENT.md)** (config in Git, secrets separation, traceability).

---

## 2. Companion skills

Companion skills usually live in your user or project skills directory (location depends on your AI coding assistant). They work alongside this project’s MCP tools and prompts.

### Tool Evaluator (`tool-evaluator`)

Evaluates tools, platforms, libraries, MCP servers, SaaS products, CLIs, AI agents, dashboards, and internal utilities for real-world adoption.

**Use when you ask to:**
- Evaluate a tool or platform
- Compare multiple tools
- Assess architectural fit
- Recommend adopt / reject / pilot
- Identify hidden risks or implementation burden
- Create a scorecard or decision memo
- Review a tool for DevSecOps, GitOps, Grafana, Kubernetes, ArgoCD, GitLab, AI agent, MCP, or cloud-native workflows

**Evaluation categories:**
- Problem Fit, Capability Fit, Integration Fit
- **Data Hydration & Readiness** (data availability, quality, transformation effort, AI readiness)
- Security & Compliance, Operational Fit, Cost & Risk

**Output:** Summary, best-fit use cases, scorecard (1–10), data hydration assessment, strengths, weaknesses, security/compliance considerations, recommendation, next steps.

**Location:** Install per your assistant’s documentation (often a user-level `skills/` tree); filenames follow each skill’s `SKILL.md` layout.

---

### Pipeline Auditor (`pipeline-auditor`)

Evaluates CI/CD pipelines, GitLab pipelines, GitHub Actions, Argo CD/Flux configs, and deployment workflows for security and compliance.

**Use when you ask to:**
- Audit a CI/CD pipeline
- Review GitLab pipeline or GitHub Actions workflow
- Assess Argo CD, Flux, or GitOps configuration
- Evaluate deployment workflows, promotion controls, secrets handling

**Output:** Summary, strengths, weaknesses, risks, compliance concerns, remediations, verdict.

**Location:** `skills/pipeline-auditor/` (in repo); copy into your skills location as needed.

---

### Compliance Control Mapper (`compliance-control-mapper`)

Maps tool or pipeline capabilities to NIST 800-53 control families. Supports engineering analysis; not a formal compliance assessment.

---

### SBOM / Provenance Reviewer (`sbom-provenance-reviewer`)

Evaluates software supply chain posture for pipelines, images, builds, and dependencies.

**Use when you ask to:**
- Assess SBOM presence and completeness
- Evaluate provenance, attestation, signing (cosign, sigstore)
- Review dependency traceability and build reproducibility
- Assess vulnerability visibility and third-party risk

**Output:** Summary, Supply Chain Scorecard (1–10), strengths, gaps, compliance considerations, mitigations, recommendation, next steps.

**Location:** `skills/sbom-provenance-reviewer/` (in repo); copy into your skills location as needed.

**Use when you ask to:**
- Map a tool or pipeline to NIST 800-53 controls
- Assess compliance posture for FedRAMP or FISMA
- Identify control gaps and compensating controls

**Output:** Control family mapping, capability-to-control mapping, gaps, FedRAMP/FISMA considerations.

**Location:** `skills/compliance-control-mapper/` (in repo); copy into your skills location as needed.

---

### Security Evaluator (`security-evaluator`)

Evaluates tools, architectures, code changes, CI/CD workflows, GitOps platforms, and cloud-native systems from a security and compliance perspective.

**Use when you ask to:**
- Review something for security risk
- Assess a design for security concerns
- Evaluate a tool for enterprise or government use
- Identify compliance gaps
- Create a security scorecard or mitigation plan

**Security domains:** Identity/access, RBAC, secrets, audit logging, encryption, supply chain, policy enforcement, incident response, data exposure, vendor risk, and more.

**Regulated/federal additions:** FedRAMP alignment, NIST 800-53 implications, FISMA expectations, audit evidence, separation of duties, policy-as-code, change control.

**Output:** Security summary, threat/risk areas, scorecard, strengths, risks/gaps, compliance considerations, mitigations, operational considerations, recommendation, next validation steps.

**Location:** Install per your assistant’s documentation (`SKILL.md`, `prompt-template.md`, etc.).

---

## 3. How they work together

| Component | Role |
|-----------|------|
| **MCP server** (`evaluate_tool`, `compare_tools`) | Runs the structured grading workflow (grading → gap analysis → executive summary) via Pydantic AI agents. |
| **Project prompts** (`prompts/*.md`) | Define evaluation criteria for the MCP/API workflow. |
| **Tool Evaluator skill** | Guides ad-hoc evaluations in chat: broader adoption fit, data hydration, integration burden. |
| **Security Evaluator skill** | Guides security-focused evaluations: threats, mitigations, FedRAMP/NIST/FISMA. |
| **GitOps practices** | Keeps edits aligned with config-in-Git, secrets separation, and traceability. |

**Typical flow:**
- For **structured, automated evaluations** (grade, verdict, artifacts): use the MCP tools or API.
- For **ad-hoc adoption or security assessments** in chat: ask your assistant to evaluate a tool; the Tool Evaluator or Security Evaluator skill will apply.
- For **compliance-specific evaluations**: use the FedRAMP/NIST/FISMA prompt in `prompts/` or the Security Evaluator skill’s compliance variant.

---

## 4. Installing the skills

1. Create the skill directories your environment expects (see your tool’s docs for the user skills path).
2. Add `SKILL.md`, `prompt-template.md`, and `reference.md` (for tool-evaluator) per the skill structure.
3. Reload the editor or assistant so it picks up the new skills.

---

## 5. Skill roadmap

Pipeline Auditor, Compliance Control Mapper, and SBOM/Provenance Reviewer are implemented in `skills/`. See [SKILLS-AND-COMPETENCIES.md](SKILLS-AND-COMPETENCIES.md) for the full competency model.
