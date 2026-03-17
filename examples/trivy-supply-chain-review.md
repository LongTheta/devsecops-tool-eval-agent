# Supply Chain Review: Trivy

**Target:** Trivy — vulnerability scanner, SBOM generator  
**Type:** Security / supply chain tool  
**Framework:** SBOM / Provenance Reviewer skill  
**Date:** Sample review

---

## 1. Summary

Trivy generates SBOM (CycloneDX, SPDX), scans for vulnerabilities, and supports policy-as-code. As a supply chain tool, it strengthens posture when integrated into CI. **Verdict: Strong** — Trivy itself has good supply chain hygiene; integration into pipelines determines overall posture.

---

## 2. Supply Chain Scorecard (1–10 each)

| Category | Score | Justification |
|----------|-------|---------------|
| SBOM presence | 9 | Generates CycloneDX, SPDX; outputs in CI |
| SBOM completeness | 8 | Direct + transitive for containers, filesystems, lockfiles |
| Dependency traceability | 8 | Lockfile support; SBOM links to components |
| Artifact provenance | 6 | Trivy does not produce provenance; CI must add |
| Build reproducibility | N/A | Scanner; not a build tool |
| Signing | 7 | Binary distribution; verification via checksums |
| Attestation support | 5 | No built-in attestation; use with cosign |
| Vulnerability visibility | 9 | CVE mapping; severity; remediation guidance |
| Registry trust | 7 | Digest pinning recommended; registry-agnostic |
| Third-party risk | 8 | CVE visibility; dependency freshness via scanning |

---

## 3. Strengths

- SBOM output (CycloneDX, SPDX) supports compliance
- Broad CVE coverage; actively maintained
- Policy-as-code via Rego; GitOps-friendly
- Single binary; no daemon; runs in CI easily

---

## 4. Gaps / Risks

- Trivy does not produce build provenance; pair with cosign/sigstore
- Attestation requires pipeline integration
- Policy authoring has learning curve

---

## 5. Compliance Considerations

- **SA-11:** Developer security testing — Trivy supports
- **SI-7:** Software integrity — SBOM and vuln visibility support
- **RA-5:** Vulnerability scanning — core capability

---

## 6. Required Mitigations

1. Integrate Trivy SBOM output with cosign for attestation
2. Add Trivy to CI; block on high/critical or policy
3. Store SBOM in artifact registry or SBOM store
4. Document policy rules for blocking vs advisory

---

## 7. Final Recommendation

**Strong** — Trivy is a strong supply chain tool. Use in CI with SBOM generation and pair with signing/attestation for full posture.

---

## 8. Next Steps

1. Run Trivy in CI on representative images and lockfiles
2. Configure SBOM output format for downstream consumers
3. Integrate with cosign for attestation
4. Define Rego policies for blocking criteria
