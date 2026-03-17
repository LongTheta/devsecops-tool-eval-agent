# Pipeline Audit Example: GitLab CI

## Input

**Target:** `.gitlab-ci.yml` (build and deploy pipeline)  
**Type:** GitLab pipeline  
**Environment:** AWS EKS; dev, stage, prod  
**Compliance context:** FedRAMP Moderate target

## Output

### 1. Summary

The pipeline implements basic build, test, and deploy stages with manual promotion to production. Secrets are stored in GitLab CI/CD variables (masked). **Verdict: Acceptable with conditions** — add SBOM generation, attestation, and promotion audit trail to meet FedRAMP supply chain expectations.

### 2. Strengths

- Manual gate for production deployment
- Secrets in GitLab variables (masked in logs)
- Separate stages for dev, stage, prod
- Docker layer caching for build speed

### 3. Weaknesses

- No SBOM generation
- No artifact signing or attestation
- No provenance for build artifacts
- Limited audit trail for promotion decisions

### 4. Risks

| Risk | Severity |
|------|----------|
| No SBOM for supply chain visibility | High |
| No attestation for artifact integrity | High |
| Promotion audit trail not exportable | Medium |
| No drift detection for deployed config | Medium |

### 5. Compliance / Security Concerns

- **AU (Audit):** Promotion decisions need auditable trail
- **SA (Supply chain):** SBOM and provenance required for FedRAMP
- **SI (Integrity):** Attestation supports SI-7

### 6. Recommended Remediations

1. Add Trivy or Syft to generate SBOM in build stage
2. Add cosign for container image signing
3. Store attestations in OCI registry or dedicated store
4. Add promotion approval audit log export

### 7. Verdict

**Acceptable with conditions** — implement SBOM, signing, and attestation before production use in FedRAMP environment.

### 8. Next Steps

1. POC SBOM generation in build stage
2. Integrate cosign into pipeline
3. Define attestation predicate schema
4. Add promotion audit export to SIEM or logging
