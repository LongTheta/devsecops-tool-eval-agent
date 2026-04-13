# GitOps Alignment

This project applies GitOps principles to keep configuration in Git, support traceability and auditability, and align with DevSecOps and compliance expectations.

---

## 1. Configuration in Git (Authoritative Baseline)

| Principle | How this project applies |
|-----------|--------------------------|
| **Git as source of truth** | Prompt templates live under `prompts/` and are version-controlled. Changes to evaluation criteria are made via MR/PR and reviewed before use. |
| **No config in code** | Evaluation behavior is driven by files in `prompts/` (and optional `ToolEvalDependencies.prompt_templates_path`). No hardcoded prompts. |
| **Reproducibility** | A given commit defines the exact prompts and logic used for evaluations; re-running from that commit reproduces the same behavior. |

---

## 2. Traceability and Auditability

| Principle | How this project applies |
|-----------|--------------------------|
| **Evaluation identity** | Each run produces an `evaluation_id` (e.g. `tool_name_YYYYMMDD_HHMMSS`) and writes artifacts under `evaluations/<evaluation_id>/`. |
| **Immutable artifacts** | Outputs (`evaluation.md`, `assessment.md`, `summary.md`) are written once per run and can be committed to Git or stored in an audit-friendly store. |
| **Structured outputs** | Pydantic models (`ToolEvaluationOutput`, etc.) include `evaluation_date`, tool name, grades, and verdicts for audit and reporting. |
| **API response** | `POST /api/v1/evaluate` returns `evaluation_id` and full results so callers can log and trace requests. |

---

## 3. Secrets and Config Separation

| Principle | How this project applies |
|-----------|--------------------------|
| **Secrets out of repo** | API keys and tokens are not stored in code or in `prompts/`. Use `.env` (local) or cluster Secrets (Kubernetes). |
| **Config vs secrets** | Non-sensitive settings (e.g. `prompt_templates_path`, `output_directory`, model name) can come from env or ConfigMap; `OPENAI_API_KEY` and `GITLAB_TOKEN` from Secret. |
| **.env.example** | Documents required and optional env vars without values. Production deploys should use a Secret manager or Kubernetes Secret. |

---

## 4. Deployment and GitOps Readiness

- **Deployments**: When running in Kubernetes or a GitOps-managed environment, use ConfigMaps for non-sensitive config and Secrets for credentials. See [DEPLOYMENT.md](DEPLOYMENT.md).
- **Branch strategy**: If evaluation outputs are committed to Git, follow your org’s branch structure and use a dedicated path or branch (e.g. `evaluations/` or `reports/`) so they don’t mix with application config.
- **MCP / AI integration**: This agent can be exposed as an MCP server or backend for AI-assisted development (e.g. GitHub Copilot, Claude), providing tool-evaluation insights alongside deployment data.

---

## 5. Compliance Mapping (Summary)

| Need | This project |
|------|--------------|
| Configuration baseline | Prompts and evaluation logic in Git |
| Change control | Prompt changes via MR/PR |
| Audit and logging | Evaluation IDs, timestamps, persisted artifacts |
| DevSecOps pipeline | Tool evaluation supports pipeline and tooling decisions |

---

## 6. Practices for Contributors

1. **Prompts**: Add or change prompts only under `prompts/` and via version-controlled files; no inline prompt strings that bypass review.
2. **Secrets**: Do not commit `.env`, API keys, or tokens. Use `.env.example` as the template.
3. **Evaluation outputs**: Treat `evaluations/` as audit artifacts; if committing them, use a consistent path and optional branch strategy per org policy.
4. **Dependencies**: Keep `pyproject.toml` and lockfile in Git so builds are reproducible (GitOps-friendly supply chain).

---

## 7. AI-assisted development

When using this project with an AI coding assistant:

- Follow the GitOps practices in this document (config in Git, secrets separation, traceability).
- **Companion skills** (Tool Evaluator, Security Evaluator) support ad-hoc evaluations in chat when installed per your environment. See [IDE-SETUP.md](IDE-SETUP.md) for details.
