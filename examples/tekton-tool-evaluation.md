# Tool Evaluation: Tekton

**Evaluated:** Tekton — Kubernetes-native CI/CD  
**Framework:** 7-dimension tool evaluation  
**Date:** Sample evaluation

---

## Summary

Tekton provides Kubernetes-native pipelines via custom resources (Pipeline, Task, PipelineRun). It runs entirely in-cluster and integrates with GitOps. **Recommendation: PILOT** — strong for K8s-native CI; evaluate vs Dagger for pipeline-as-code and vs existing CI (GitHub Actions, GitLab) for migration cost.

---

## Best Fit Use Cases

- Kubernetes-native CI/CD (no external runner)
- Pipeline-as-code with K8s CRDs
- GitOps-managed pipelines
- Teams already on Kubernetes seeking in-cluster CI
- Custom tasks and reusable pipelines

---

## Evaluation Scorecard (1–10)

| Category | Score | Justification |
|----------|-------|---------------|
| Problem Fit | 8 | K8s-native CI; clear scope |
| Capability Fit | 7 | Tasks, Pipelines, Triggers; catalog; ecosystem |
| Integration Fit | 7 | K8s; Git; OCI; some CI integrations |
| Data Hydration & Readiness | 7 | Pipeline state in cluster; results |
| Security & Compliance | 7 | K8s RBAC; secrets; supply chain via tasks |
| Operational Fit | 6 | Operational complexity; catalog maintenance |
| Cost & Risk | 8 | Apache 2.0; CDF; no vendor lock-in |

**Total score:** 7.1 / 10  
**Final grade:** B-  
**Verdict:** PILOT

---

## Dagger vs Tekton

| Dimension | Dagger | Tekton |
|-----------|--------|--------|
| Execution | Local or CI | In-cluster only |
| Model | SDK (Go, Python, etc.) | K8s CRDs (YAML) |
| Portability | Local/CI parity | K8s-only |
| Migration | From YAML CI | From external CI |

---

## Final Recommendation

**PILOT** — Tekton is promising for K8s-native CI. Pilot on a non-critical pipeline; assess operational overhead and catalog fit. Consider Dagger for local/CI parity.

---

## Next Steps

1. Pilot with Tekton Pipelines on dev cluster
2. Evaluate Tekton Catalog vs custom tasks
3. Assess Triggers for Git/webhook integration
4. Compare migration cost vs Dagger or existing CI
