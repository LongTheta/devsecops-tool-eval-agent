# Tool Evaluation: Flux

**Evaluated:** Flux — GitOps continuous delivery for Kubernetes  
**Framework:** 7-dimension tool evaluation  
**Date:** Sample evaluation

---

## Summary

Flux is a mature, CNCF-incubated GitOps controller for Kubernetes. It syncs cluster state from Git (and OCI, Helm registries) with a modular architecture (source, kustomize, helm, notification controllers). **Recommendation: ADOPT** — strong alternative to Argo CD for GitOps; lighter weight; good fit for teams preferring Flux's controller model.

---

## Best Fit Use Cases

- Declarative deployment from Git, OCI, or Helm registries
- Drift detection and reconciliation
- Multi-tenant GitOps with Flux Kustomization/HelmRelease
- Teams preferring Flux's controller architecture over Argo CD
- Image automation (auto-update from registry)

---

## Evaluation Scorecard (1–10)

| Category | Score | Justification |
|----------|-------|---------------|
| Problem Fit | 9 | Direct GitOps CD; clear scope; CNCF |
| Capability Fit | 8 | Source, Kustomize, Helm, OCI; image automation; notification |
| Integration Fit | 8 | Git, Helm, Kustomize; Prometheus; webhook |
| Data Hydration & Readiness | 7 | Git/OCI as source; metrics for observability |
| Security & Compliance | 8 | RBAC; audit via K8s; supply chain via pipeline |
| Operational Fit | 8 | Mature; modular; good docs |
| Cost & Risk | 9 | Apache 2.0; CNCF; no vendor lock-in |

**Total score:** 8.1 / 10  
**Final grade:** B+  
**Verdict:** ADOPT

---

## Argo CD vs Flux

| Dimension | Argo CD | Flux |
|-----------|---------|------|
| Architecture | Monolithic app | Modular controllers |
| UI | Web UI built-in | Optional Weave GitOps UI |
| Image automation | ApplicationSet | Image automation controller |
| OCI source | Supported | Native |
| Maturity | CNCF Incubating | CNCF Incubating |

---

## Final Recommendation

**ADOPT** — Flux is production-ready for GitOps. Choose Flux for modularity and OCI-native workflows; Argo CD for built-in UI and ApplicationSet patterns.

---

## Next Steps

1. Define Kustomization/HelmRelease structure
2. Configure image automation if using registry-based updates
3. Add pipeline-level SBOM and signing for regulated environments
