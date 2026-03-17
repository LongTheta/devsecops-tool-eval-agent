# Pipeline Auditor – Invocation Prompt Template

Copy and fill in the placeholders. Omit sections that do not apply.

```
Audit the following pipeline or GitOps configuration:

**Target:** [pipeline name, repo path, or config file]
**Type:** [e.g., GitLab pipeline, GitHub Actions, Argo CD, Flux, Tekton, custom]
**Environment:** [e.g., dev/stage/prod; cloud, on-prem]
**Compliance context:** [e.g., none, FedRAMP Moderate, SOC2]

**Config or path:**
[Paste relevant YAML/config snippets or path to files]

**Context (if known):**
- Promotion path: [e.g., dev → stage → prod]
- Secrets source: [e.g., Vault, GitLab CI vars, GitHub Secrets]
- Artifact handling: [e.g., container registry, SBOM output]

Return:
- Summary
- Strengths
- Weaknesses
- Risks
- Compliance / security concerns
- Recommended remediations
- Verdict (Acceptable | Acceptable with conditions | Needs remediation | Not acceptable)
```

## Example

```
Audit the following pipeline or GitOps configuration:

**Target:** .gitlab-ci.yml in platform/deploy
**Type:** GitLab pipeline
**Environment:** AWS EKS; dev, stage, prod
**Compliance context:** FedRAMP Moderate target

**Config or path:**
[paste .gitlab-ci.yml or key stages]

**Context:**
- Promotion path: merge to main → stage; manual gate → prod
- Secrets source: GitLab CI/CD variables (masked)
- Artifact handling: ECR for images; no SBOM today

Return:
- Summary
- Strengths
- Weaknesses
- Risks
- Compliance / security concerns
- Recommended remediations
- Verdict
```
