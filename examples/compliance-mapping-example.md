# Compliance Mapping Example: Argo CD

## Input

**Target:** Argo CD (GitOps deployment)  
**Environment:** FedRAMP Moderate target  
**Known capabilities:** RBAC, SSO, audit logs, Git as source of truth, multi-cluster

## Output

### 1. Control Family Mapping

| Family | Addressed | Partially | Not Addressed | Notes |
|--------|-----------|-----------|---------------|-------|
| AC | ✓ | | | RBAC, SSO |
| AU | ✓ | | | Audit logs; retention configurable |
| CM | ✓ | | | GitOps; IaC; drift detection |
| IA | ✓ | | | SSO; OIDC; service accounts |
| IR | | ✓ | | Rollback; no formal IR integration |
| RA | | ✓ | | CVE scanning via plugins |
| SA | | ✓ | | Supply chain via image scanning |
| SC | ✓ | | | TLS; secrets externalization |
| SI | | ✓ | | Integrity via Git; attestation partial |

### 2. Capability-to-Control Mapping

| Capability | Family | Controls | Gap |
|------------|--------|----------|-----|
| RBAC | AC | AC-2, AC-3, AC-6 | Full |
| Audit logs | AU | AU-2, AU-6, AU-9 | Full |
| Git as source | CM | CM-2, CM-3 | Full |
| SSO/OIDC | IA | IA-2, IA-5 | Full |
| Secrets externalization | SC | SC-13 | Full |
| SBOM/provenance | SA, SI | SA-11, SI-7 | Partial |

### 3. Gaps and Compensating Controls

**Critical gaps:** None for core GitOps use.

**High-priority gaps:**
- SBOM/provenance for deployed images — compensate with pipeline-level SBOM and signing
- Formal IR integration — compensate with runbooks and alerting

**Compensating controls:**
- Use Trivy/Syft in CI for SBOM; cosign for signing
- Integrate Argo CD audit logs with SIEM

### 4. FedRAMP / FISMA Considerations

- **FedRAMP readiness:** Partial — core controls addressed; supply chain needs pipeline-level support
- **Key blockers:** SBOM and attestation for container images
- **Recommendations:** Add SBOM generation and signing to build pipeline; document compensating controls

### 5. Disclaimer

*This mapping supports engineering analysis. It is not a formal compliance assessment. Formal authorization requires assessor review.*
