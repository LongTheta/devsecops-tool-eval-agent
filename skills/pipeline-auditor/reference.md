# Pipeline Auditor – Evaluation Criteria Reference

Use when building the pipeline assessment. Focus on areas relevant to the pipeline type and environment.

## Secrets Handling

| Criterion | What to Assess |
|-----------|----------------|
| Storage | Where are secrets stored? Vault, CI vars, env files? |
| Exposure | Risk of secrets in logs, artifacts, or PR diffs |
| Rotation | How are secrets rotated? Manual vs automated |
| Masking | Are secrets masked in job logs? |
| Least privilege | Do jobs have minimal secret access? |

## Artifact Traceability

| Criterion | What to Assess |
|-----------|----------------|
| SBOM | Is SBOM generated? Format (CycloneDX, SPDX)? |
| Provenance | Build attestation? SLSA provenance? |
| Signing | Are artifacts signed? Cosign, Notary? |
| Chain of custody | Build → registry → deploy traceability |

## Promotion and Deployment

| Criterion | What to Assess |
|-----------|----------------|
| Promotion gates | Manual vs automatic; approval requirements |
| Environment promotion | Clear path (dev → stage → prod)? |
| Rollback | Rollback procedure; GitOps revert capability |
| Drift detection | GitOps sync; config drift detection |

## Supply Chain

| Criterion | What to Assess |
|-----------|----------------|
| Dependency pinning | Lockfiles; base image tags |
| Build reproducibility | Cache usage; deterministic builds |
| Third-party actions | GitHub Actions from marketplace; trust boundaries |

## Compliance Mapping (NIST 800-53)

| Control family | Pipeline relevance |
|----------------|-------------------|
| AC | Access control for pipeline runners, service accounts |
| AU | Audit logging of pipeline runs, approvals |
| CM | Configuration management; IaC, drift |
| IA | Identity for pipeline identity, service accounts |
| IR | Incident response; pipeline failure handling |
| RA | Risk assessment; pipeline risk posture |
| SA | System and services acquisition; supply chain |
| SC | System and communications; secrets, encryption |
| SI | System integrity; build integrity, attestation |

See [docs/COMPLIANCE-CONTROL-MAP.md](../../docs/COMPLIANCE-CONTROL-MAP.md) for full mapping.
