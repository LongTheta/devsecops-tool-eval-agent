# SBOM / Provenance Reviewer – Invocation Prompt Template

Copy and fill in the placeholders. Omit sections that do not apply.

```
Perform a supply chain / SBOM / provenance review of the following:

**Target:** [pipeline, image, build system, or dependency set]
**Type:** [e.g., CI/CD pipeline, container image, npm/pip/Go modules]

**Context:**
- Environment: [e.g., FedRAMP Moderate, enterprise internal]
- Build tool: [e.g., Docker, GitHub Actions, Tekton]
- Registry: [e.g., ECR, GCR, Artifact Registry]

**Known capabilities (if any):**
- [e.g., SBOM: CycloneDX in CI; Signing: cosign]
- [e.g., Provenance: SLSA L2]

**Config or path:**
[Paste relevant config, Dockerfile snippet, or path]

Return:
- Summary
- Supply Chain Scorecard (1–10 for each category)
- Strengths
- Gaps / Risks
- Compliance considerations
- Required mitigations
- Final recommendation (Strong | Moderate with controls | High risk | Pilot only)
- Next steps
```

## Example

```
Perform a supply chain / SBOM / provenance review of the following:

**Target:** .github/workflows/build.yml
**Type:** GitHub Actions CI/CD pipeline

**Context:**
- Environment: FedRAMP Moderate target
- Build tool: Docker, GitHub Actions
- Registry: ECR

**Known capabilities:**
- Trivy scan in CI
- No SBOM output today
- No signing

**Config or path:**
[paste workflow YAML]

Return:
- Summary
- Supply Chain Scorecard
- Strengths
- Gaps / Risks
- Compliance considerations
- Required mitigations
- Final recommendation
- Next steps
```
