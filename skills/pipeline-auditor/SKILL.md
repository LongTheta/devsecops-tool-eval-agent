---
name: pipeline-auditor
description: Evaluates CI/CD pipelines, GitLab pipelines, GitHub Actions workflows, Argo CD/Flux/GitOps configurations, and deployment workflows for security, compliance, and operational posture. Use when the user asks to audit a pipeline, review CI/CD config, assess GitOps setup, evaluate deployment workflows, check pipeline security, or identify promotion/drift/secrets concerns.
---

# Pipeline Auditor

Evaluates CI/CD pipelines, GitOps configurations, and deployment workflows from a security, compliance, and operational perspective. Produces structured assessments with strengths, weaknesses, risks, and remediations.

## When to Use

- Audit a CI/CD pipeline
- Review GitLab pipeline or GitHub Actions workflow
- Assess Argo CD, Flux, or GitOps configuration
- Evaluate deployment workflows
- Check pipeline security (secrets, provenance, promotion controls)
- Identify drift detection, rollback, or policy concerns

## Evaluation Areas

| Area | What to Assess |
|------|----------------|
| **Secrets handling** | Secrets in env vs vault; exposure risk; rotation; masking |
| **Artifact traceability** | SBOM, provenance, signed artifacts; build-to-deploy chain |
| **Supply chain / provenance** | Dependency pinning; attestation; SLSA levels where applicable |
| **Promotion controls** | Promotion gates; approval workflows; environment promotion path |
| **Rollback and drift** | Rollback capability; drift detection; GitOps sync status |
| **Policy and compliance** | Policy-as-code; guardrails; audit evidence; NIST/FedRAMP implications |
| **Least privilege** | Pipeline runner permissions; service account scope |
| **Audit logging** | Pipeline run logs; retention; export for audit |
| **Network exposure** | Pipeline access to prod; egress controls |
| **Build integrity** | Reproducible builds; cache hygiene; tamper resistance |

## Output Structure

Produce assessments in this format:

```markdown
## 1. Summary
[2–4 sentence overview of pipeline posture and bottom-line verdict]

## 2. Strengths
[Bullet list of positive findings]

## 3. Weaknesses
[Bullet list of gaps or concerns]

## 4. Risks
[Prioritized risks: High / Medium / Low with brief description]

## 5. Compliance / Security Concerns
[Relevant for regulated environments: NIST, FedRAMP, audit evidence]

## 6. Recommended Remediations
[Prioritized, actionable remediations]

## 7. Verdict
[One of: Acceptable | Acceptable with conditions | Needs remediation | Not acceptable]
```

## Guidelines

- Be practical and engineering-focused; avoid vague praise.
- Call out assumptions (e.g., "assuming GitLab SaaS").
- Highlight unknowns where config or context is missing.
- For regulated environments, explicitly address audit evidence and control mapping.

---

## Invocation Prompt Template

Use the template in [prompt-template.md](prompt-template.md). Fill in placeholders; omit sections that do not apply.
