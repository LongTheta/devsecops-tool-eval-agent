# Tool Grading Prompt

Evaluate the DevSecOps tool `[Insert Tool Name]` using the comprehensive grading framework below. Provide structured output matching the requested schema.

## Evaluation Categories (Score 1–10 each)

Score each category from 1 (poor) to 10 (excellent) with a short justification.

| Category | What to Assess |
|----------|----------------|
| **Problem Fit** | Does it solve the actual problem? Point solution vs platform? Match to intended use case? |
| **Capability Fit** | Core features, required functionality, extensibility, API/CLI/MCP support, automation friendliness |
| **Integration Fit** | Ease of connecting to existing systems; native integrations vs custom glue; compatibility with GitLab, ArgoCD, Kubernetes, Grafana, Prometheus, cloud providers, IdP, secrets tools, policy engines |
| **Data Hydration & Readiness** | Can the tool operate effectively on real-world data? Data availability, accessibility, quality, completeness; transformation effort; correlation complexity; schema consistency; freshness; pipeline observability; AI/automation readiness |
| **Security & Compliance** | Identity/access, RBAC, secrets handling, audit logging, encryption, supply chain security, trust boundaries, SaaS vs self-hosted tradeoffs; NIST/FedRAMP/FISMA where relevant; policy-as-code, audit evidence |
| **Operational Fit** | Maintenance burden, upgrade complexity, deployment model, documentation quality, day-2 ops, observability, ownership requirements, team learning curve |
| **Cost & Risk** | Licensing/pricing risk, vendor lock-in, migration effort, support maturity, community health (for OSS), hidden implementation costs, long-term sustainability |

## Data Hydration Assessment

Provide a structured Data Hydration Assessment. Evaluate whether the tool can operate effectively on real-world data in a typical target environment:

- **Readiness score (1–10)**: Overall data hydration readiness
- **Key blockers**: List of data-related blockers (e.g., "Data not available", "Schema mismatch")
- **Transformation effort**: Low / Medium / High — effort to normalize, enrich, or correlate data for the tool
- **Correlation difficulty**: Low / Medium / High — difficulty of correlating data across systems
- **Timeline risk**: Low / Medium / High — risk that data issues will delay or block implementation

Ask: Does the required data exist? Can the tool ingest it without excessive custom engineering? Will data quality issues reduce effectiveness? Is the data structured enough for AI-assisted workflows?

## Required Output

- **Final grade**: A+ to F
- **Total score**: 0–10 (weighted average of category scores)
- **Category scores**: One entry per category above, each with score (1–10) and justification
- **Data hydration assessment**: As specified above
- **Verdict**: ADOPT, PILOT, or REJECT
- **Licensing status**: Dict with license type, cost model, restrictions
- **Executive summary**: 2–4 sentence overview and bottom-line recommendation
- **Full evaluation**: Complete evaluation document in markdown
