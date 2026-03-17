# Tool Evaluation: Argo CD

**Evaluated:** Argo CD — declarative GitOps continuous delivery for Kubernetes  
**Framework:** 7-dimension tool evaluation + Data Hydration + Pipeline Auditor lens  
**Date:** Sample evaluation

---

## Summary

Argo CD is a mature, CNCF-incubated GitOps controller for Kubernetes. It syncs cluster state from Git and provides drift detection, rollback, and multi-cluster management. **Recommendation: ADOPT** for teams standardizing on GitOps. Strong fit for Kubernetes-native platforms; ApplicationSet and promotion controls require deliberate design.

---

## Best Fit Use Cases

- Declarative deployment from Git as single source of truth
- Drift detection and automated sync for Kubernetes manifests
- Multi-cluster and multi-tenant GitOps
- Promotion workflows (dev → stage → prod) with manual gates or automated sync
- Teams already on Kubernetes seeking GitOps adoption

---

## Evaluation Scorecard (1–10)

| Category | Score | Justification |
|----------|-------|---------------|
| Problem Fit | 9 | Directly addresses GitOps CD; clear scope; widely adopted |
| Capability Fit | 8 | ApplicationSet, SSO, RBAC, audit logs; CLI and API |
| Integration Fit | 8 | Git, Helm, Kustomize, raw YAML; Prometheus metrics; webhook triggers |
| Data Hydration & Readiness | 7 | Git as source; limited external data; observability via metrics |
| Security & Compliance | 8 | RBAC, SSO, audit logs; supply chain via pipeline-level SBOM |
| Operational Fit | 8 | Mature; good docs; sync status, rollback; some operational complexity |
| Cost & Risk | 9 | Apache 2.0; CNCF; no vendor lock-in |

**Total score:** 8.1 / 10  
**Final grade:** B+  
**Verdict:** ADOPT

---

## Data Hydration & Integration Considerations

- **Readiness score:** 7/10
- **Key blockers:** None for typical GitOps; external config (e.g., feature flags) requires separate tooling
- **Transformation effort:** Low — Git is the source; no heavy ETL
- **Correlation difficulty:** Low — sync status, health, and metrics are straightforward
- **Timeline risk:** Low

---

## Security & Compliance Considerations

- **RBAC:** Project-scoped; SSO via OIDC/SAML
- **Audit logs:** Configurable; exportable for SIEM
- **Secrets:** Externalized (e.g., External Secrets, Sealed Secrets); Argo CD does not store secrets in Git
- **Supply chain:** SBOM and provenance are pipeline concerns; Argo CD deploys what CI produces
- **NIST mapping:** AC, AU, CM, IA, SC well-addressed; SA/SI need pipeline-level SBOM and attestation

---

## Operational Considerations

- **Sync model:** Declarative; automatic or manual; health checks
- **ApplicationSet:** Scalable multi-app/multi-cluster; requires careful templating
- **Drift:** Out-of-sync detection; self-heal or alert
- **Rollback:** Git revert or sync to previous revision
- **Day-2:** Upgrade path; HA; resource limits; cache tuning

---

## Final Recommendation

**ADOPT** — Argo CD is production-ready for GitOps on Kubernetes. Use ApplicationSet with clear promotion and drift policies. Complement with pipeline-level SBOM and attestation for regulated environments.

---

## Next Steps

1. Define ApplicationSet structure and promotion gates (manual vs auto)
2. Integrate audit logs with SIEM or logging platform
3. Add SBOM generation and signing in CI; document compensating controls for SA/SI
4. See [argo-cd-gitops-review.md](argo-cd-gitops-review.md) for pipeline/GitOps posture review
