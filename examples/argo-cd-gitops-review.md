# Pipeline / GitOps Review: Argo CD

**Target:** Argo CD deployment model and GitOps posture  
**Type:** GitOps controller, Kubernetes CD  
**Context:** ApplicationSet, promotion, drift, operational/security posture  
**Framework:** Pipeline Auditor + Compliance Control Mapper

---

## 1. Summary

Argo CD implements GitOps by syncing Kubernetes state from Git. ApplicationSet enables scalable multi-app and multi-cluster patterns. **Verdict: Acceptable with conditions** — design promotion gates, drift policy, and audit trail export for production and regulated use.

---

## 2. Strengths

- Git as single source of truth; declarative, auditable
- Drift detection and sync status visibility
- ApplicationSet for templated, scalable deployments
- RBAC and SSO; audit logs configurable
- Rollback via Git revert or sync to previous revision
- Multi-cluster and project isolation

---

## 3. Weaknesses

- ApplicationSet complexity can grow; governance needed
- Promotion path (dev → prod) is custom; no built-in promotion gates
- Audit log export requires configuration; not always SIEM-ready out of the box
- Supply chain (SBOM, attestation) is outside Argo CD; must be in CI

---

## 4. Risks

| Risk | Severity |
|------|----------|
| Promotion without approval in auto-sync | High |
| ApplicationSet misconfiguration → broad blast radius | Medium |
| Audit trail not retained or exportable | Medium |
| Drift self-heal overwrites manual changes | Low (by design) |

---

## 5. Compliance / Security Concerns

- **AU (Audit):** Ensure audit logs are retained and exportable for assessor review
- **CM (Configuration):** GitOps supports CM-2, CM-3; document change control
- **SA/SI (Supply chain):** SBOM and attestation in CI; Argo CD deploys signed artifacts
- **AC (Access):** RBAC and SSO; least-privilege project scoping

---

## 6. Recommended Remediations

1. Define promotion strategy: manual sync for prod or approval gates
2. Document ApplicationSet governance and blast-radius limits
3. Configure audit log retention and export to SIEM
4. Add pipeline-level SBOM and cosign; pin image digests in manifests
5. Use projects and namespaces to isolate tenants

---

## 7. Verdict

**Acceptable with conditions** — implement promotion controls, audit export, and supply chain (SBOM/signing) in CI before production use in regulated environments.

---

## 8. Next Steps

1. Map to NIST controls — see [compliance-mapping-example.md](compliance-mapping-example.md)
2. Integrate with pipeline (e.g., webhook on image build; sync after CI)
3. Establish ApplicationSet patterns and review process
