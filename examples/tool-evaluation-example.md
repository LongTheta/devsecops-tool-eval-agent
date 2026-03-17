# Tool Evaluation Example: Trivy

## Input

```json
{
  "tool_name": "Trivy",
  "tool_description": "Vulnerability scanner for containers, filesystems, and IaC. Supports SBOM generation, policy-as-code."
}
```

## Output

### Executive Summary

Trivy is a strong fit for container and IaC vulnerability scanning in CI/CD. It offers SBOM generation (CycloneDX, SPDX), policy-as-code via Rego, and broad ecosystem support. **Recommendation: ADOPT** for teams standardizing on open-source supply chain tooling.

### Evaluation Scorecard (1–10)

| Category | Score | Justification |
|----------|-------|---------------|
| Problem Fit | 9 | Directly addresses container/IaC scanning; point solution with clear scope |
| Capability Fit | 9 | SBOM, policy engine, multiple formats; CLI and container modes |
| Integration Fit | 8 | GitHub Actions, GitLab CI, Jenkins; API for custom integration |
| Data Hydration & Readiness | 8 | Ingests container images, filesystems; SBOM input supported |
| Security & Compliance | 8 | Supply chain visibility; SBOM supports FedRAMP/NIST SA controls |
| Operational Fit | 8 | Single binary; low maintenance; active community |
| Cost & Risk | 9 | Apache 2.0; no vendor lock-in; CNCF project |

**Total score:** 8.4 / 10  
**Final grade:** B+  
**Verdict:** ADOPT

### Data Hydration Assessment

- **Readiness score:** 8/10
- **Key blockers:** None for typical container/IaC workflows
- **Transformation effort:** Low
- **Correlation difficulty:** Low
- **Timeline risk:** Low

### Strengths

- SBOM output (CycloneDX, SPDX) supports compliance and supply chain visibility
- Policy-as-code via Rego; GitOps-friendly
- Single binary; no daemon; runs in CI easily
- Broad CVE coverage; actively maintained

### Weaknesses / Risks

- Policy authoring has learning curve
- Some edge cases in IaC scanning

### Next Steps

1. Run in CI on a representative pipeline
2. Validate SBOM output format for downstream consumers
3. Define policy rules for blocking vs. advisory
