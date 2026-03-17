# Tool Evaluation: Radius

**Evaluated:** Radius — application platform for cloud-native apps  
**Framework:** 7-dimension tool evaluation  
**Date:** Sample evaluation

---

## Summary

Radius is an open-source application platform from Microsoft that focuses on recipes, environments, and cloud resource management. It aims to simplify app deployment across cloud and on-prem. **Recommendation: PILOT** — emerging; strong backing; production readiness and ecosystem still evolving.

---

## Best Fit Use Cases

- Application-centric deployment (not just containers)
- Multi-cloud and hybrid (Azure, AWS, Kubernetes)
- Recipe-based resource provisioning
- Teams exploring application platforms beyond raw Kubernetes

---

## Evaluation Scorecard (1–10)

| Category | Score | Justification |
|----------|-------|---------------|
| Problem Fit | 7 | Addresses app-platform gap; recipes and environments |
| Capability Fit | 6 | Recipes; Bicep/ARM; K8s; ecosystem early |
| Integration Fit | 6 | Azure-native; AWS/K8s support; integration patterns forming |
| Data Hydration & Readiness | 6 | Application graph; observability via Radius resources |
| Security & Compliance | 6 | RBAC; audit via platform; supply chain depends on recipes |
| Operational Fit | 5 | Newer; Microsoft-backed; operational maturity TBD |
| Cost & Risk | 7 | MIT; Microsoft; adoption and roadmap risk |

**Total score:** 6.1 / 10  
**Final grade:** C+  
**Verdict:** PILOT

---

## Strengths

- Application-centric model; recipes abstract infrastructure
- Multi-cloud (Azure, AWS, Kubernetes)
- Microsoft backing; active development
- Bicep/ARM integration for Azure users

---

## Gaps / Risks

- **Maturity:** Early; production references limited
- **Ecosystem:** Recipes and patterns still growing
- **Operational:** Upgrade, DR, and day-2 less documented
- **Lock-in:** Azure integration is strong; multi-cloud parity varies

---

## Final Recommendation

**PILOT** — Radius is promising for application platforms. Pilot on dev/test; assess fit for Azure-heavy or multi-cloud environments. Prefer pilot until production maturity is clearer.

---

## Next Steps

1. Pilot on dev environment with one recipe type
2. Evaluate vs raw Kubernetes + Helm/Kustomize
3. Assess Azure vs multi-cloud parity for your use case
4. Monitor roadmap and community growth
