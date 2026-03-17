# Tool Evaluation: Kratix

**Evaluated:** Kratix — platform-as-code via Kubernetes promises  
**Framework:** 7-dimension tool evaluation  
**Date:** Sample evaluation

---

## Summary

Kratix extends Kubernetes with a promise-based model: platform teams define "Promises" (e.g., database, object store); developers request resources that are provisioned by the platform. It is GitOps-native and aims to reduce toil. **Recommendation: PILOT** — promising for platform engineering; earlier-stage; production use requires careful evaluation of maturity and support.

---

## Best Fit Use Cases

- Platform teams offering self-service resources (databases, caches, buckets)
- GitOps-native resource provisioning
- Reducing operational toil via declarative promises
- Teams exploring platform-as-code patterns

---

## Evaluation Scorecard (1–10)

| Category | Score | Justification |
|----------|-------|---------------|
| Problem Fit | 8 | Addresses platform abstraction; clear value for platform teams |
| Capability Fit | 6 | Promise model; GitOps; ecosystem smaller than Crossplane |
| Integration Fit | 6 | Kubernetes-native; integrates with GitOps; limited third-party integrations |
| Data Hydration & Readiness | 6 | Promise state in cluster; observability via K8s APIs |
| Security & Compliance | 6 | RBAC; audit via K8s; supply chain depends on promise implementations |
| Operational Fit | 5 | Earlier-stage; smaller community; operational patterns emerging |
| Cost & Risk | 7 | Apache 2.0; Syntasso; adoption risk |

**Total score:** 6.3 / 10  
**Final grade:** C+  
**Verdict:** PILOT

---

## Strengths

- Promise-based abstraction; platform teams define capabilities once
- GitOps-native; Git as source of truth for requests
- Kubernetes-native; fits existing K8s workflows
- Reduces repetitive provisioning work

---

## Gaps / Risks

- **Maturity:** Earlier-stage; smaller community than Crossplane
- **Ecosystem:** Fewer pre-built Promises; more custom work
- **Support:** Commercial support limited; community-driven
- **Operational:** Day-2 patterns (upgrade, disaster recovery) less documented

---

## Final Recommendation

**PILOT** — Kratix is promising for platform-as-code. Run a pilot on a non-critical capability (e.g., dev database provisioning); assess fit before production use. Prefer pilot if team has bandwidth to contribute or wait for ecosystem growth.

---

## Next Steps

1. Pilot with one Promise (e.g., PostgreSQL or Redis)
2. Evaluate vs Crossplane for similar use cases
3. Assess Syntasso support and roadmap
4. Document operational runbooks for pilot
