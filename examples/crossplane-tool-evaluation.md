# Tool Evaluation: Crossplane

**Evaluated:** Crossplane — cloud-native control plane for infrastructure  
**Framework:** 7-dimension tool evaluation  
**Date:** Sample evaluation

---

## Summary

Crossplane extends Kubernetes with custom resources for cloud and infrastructure provisioning. Platform teams define Compositions; developers consume CompositeResourceDefinitions (XRDs). **Recommendation: ADOPT** — mature platform-as-code; stronger ecosystem than Kratix; production-ready for infrastructure abstraction.

---

## Best Fit Use Cases

- Infrastructure as Kubernetes resources (databases, buckets, networks)
- Platform-as-code; self-service cloud resources
- Multi-cloud (AWS, GCP, Azure, etc.) via providers
- GitOps-native infrastructure provisioning
- Reducing cloud console and CLI usage

---

## Evaluation Scorecard (1–10)

| Category | Score | Justification |
|----------|-------|---------------|
| Problem Fit | 9 | Infrastructure abstraction; clear platform value |
| Capability Fit | 8 | Providers (AWS, GCP, Azure); Compositions; XRs |
| Integration Fit | 8 | K8s-native; GitOps; provider ecosystem |
| Data Hydration & Readiness | 7 | Resource state in cluster; provider APIs |
| Security & Compliance | 7 | RBAC; provider credentials; audit via K8s |
| Operational Fit | 7 | Mature; provider upgrades; some complexity |
| Cost & Risk | 8 | Apache 2.0; CNCF; Upbound commercial option |

**Total score:** 7.7 / 10  
**Final grade:** B+  
**Verdict:** ADOPT

---

## Kratix vs Crossplane

| Dimension | Kratix | Crossplane |
|-----------|--------|------------|
| Model | Promises | Compositions + XRs |
| Focus | Platform capabilities | Infrastructure provisioning |
| Ecosystem | Smaller | Larger (providers) |
| Maturity | Earlier | More mature |

---

## Final Recommendation

**ADOPT** — Crossplane is production-ready for infrastructure-as-Kubernetes. Prefer over Kratix when infrastructure provisioning is the primary use case; Kratix for higher-level platform capabilities.

---

## Next Steps

1. Select providers (AWS, GCP, Azure) and configure credentials
2. Define Compositions for common resources
3. Expose XRs to dev teams with RBAC
4. Integrate with GitOps (Flux/Argo CD) for declarative provisioning
