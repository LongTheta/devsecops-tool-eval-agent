---
name: sbom-provenance-reviewer
description: Evaluates software supply chain posture for CI/CD pipelines, container images, build systems, and dependencies. Use when the user asks to assess SBOM, provenance, attestation, signing, supply chain security, or dependency traceability.
---

# SBOM / Provenance Reviewer

Evaluates software supply chain posture for pipelines, images, builds, and dependencies. Produces structured assessments with a supply chain scorecard, gaps, and mitigations.

## When to Use

- Assess SBOM presence and completeness
- Evaluate artifact provenance and attestation
- Review signing (cosign, sigstore, Notary)
- Check dependency traceability
- Evaluate build reproducibility
- Assess vulnerability visibility
- Review registry trust and source integrity
- Identify third-party supply chain risk

## Evaluation Areas

| Area | What to Assess |
|------|----------------|
| **SBOM presence** | CycloneDX, SPDX, or equivalent; where generated |
| **SBOM completeness** | Coverage (dependencies, transitive); depth; accuracy |
| **Dependency traceability** | Lockfiles; pinned versions; provenance to source |
| **Artifact provenance** | Build provenance; SLSA levels; in-toto attestations |
| **Build reproducibility** | Deterministic builds; cache hygiene; hermetic builds |
| **Signing** | Cosign, sigstore, Notary; key management; verification |
| **Attestation support** | Predicate types; attestation storage; verification |
| **Vulnerability visibility** | CVE mapping; scan integration; remediation path |
| **Registry trust** | Registry provenance; image signing; digest pinning |
| **Source integrity** | Source verification; commit signing; branch protection |
| **Third-party risk** | Upstream dependencies; transitive risk; maintenance |

## Output Structure

Produce assessments in this format:

```markdown
## 1. Summary
[2–4 sentence overview of supply chain posture and bottom-line recommendation]

## 2. Supply Chain Scorecard (1–10 each)
| Category | Score | Justification |
|----------|-------|---------------|
| SBOM presence | | |
| SBOM completeness | | |
| Dependency traceability | | |
| Artifact provenance | | |
| Build reproducibility | | |
| Signing | | |
| Attestation support | | |
| Vulnerability visibility | | |
| Registry trust | | |
| Third-party risk | | |

## 3. Strengths
[Bullet list of positive findings]

## 4. Gaps / Risks
[Prioritized gaps and risks]

## 5. Compliance Considerations
[SLSA, NIST, FedRAMP supply chain controls]

## 6. Required Mitigations
[Prioritized, actionable mitigations]

## 7. Final Recommendation
[One of: Strong | Moderate with controls | High risk | Pilot only]

## 8. Next Steps
[Concrete actions: tools to adopt, config changes, validation steps]
```

## Guidelines

- Be practical; focus on what can be verified or implemented.
- Call out assumptions (e.g., "assuming Docker builds").
- Distinguish SLSA levels where applicable.
- For regulated environments, reference SA (System and Services Acquisition) and SI (System and Information Integrity) controls.

---

## Invocation Prompt Template

Use the template in [prompt-template.md](prompt-template.md). Fill in placeholders; omit sections that do not apply.
