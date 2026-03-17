# SBOM / Provenance Reviewer – Evaluation Criteria Reference

Use when building the supply chain assessment. Focus on areas relevant to the target.

---

## SBOM Standards

| Standard | Format | Typical use |
|----------|--------|-------------|
| **CycloneDX** | JSON, XML | OWASP standard; widely supported by syft, Trivy, Dependency-Track |
| **SPDX** | JSON, RDF, YAML | Linux Foundation; common in Linux/kernel ecosystems |
| **SWID** | XML | NIST; less common in modern tooling |

**Good:** CycloneDX or SPDX in JSON; generated in CI; includes direct + transitive deps.  
**Weak:** No SBOM; manual lists; dev-only; missing transitive deps.

---

## SLSA Levels (High-Level)

| Level | Meaning |
|-------|---------|
| **L0** | No guarantees |
| **L1** | Build script and provenance metadata |
| **L2** | Hosted build service; provenance; hermetic |
| **L3** | Source and build integrity; two-party review |
| **L4** | Highest; two-party review + hermetic + reproducible |

**Good:** L2+ for critical artifacts; provenance in deploy pipeline.  
**Weak:** L0; no provenance; no verification at consumption.

---

## Common Tools

| Tool | Purpose |
|------|---------|
| **syft** | Generate SBOM (CycloneDX, SPDX) from containers, filesystems, packages |
| **grype** | Vulnerability scanning against SBOM or image |
| **cosign** | Sign/verify container images and blobs; keyless (Sigstore) or key-based |
| **Trivy** | SBOM + vuln scan; supports CycloneDX |
| **in-toto** | Attestation framework; SLSA provenance predicates |
| **Dependency-Track** | Consume SBOM; track vulns; policy enforcement |

**Good:** syft → SBOM; cosign → signing; grype/Trivy → vuln visibility; verification in deploy.  
**Weak:** No SBOM; no signing; vuln scans ad hoc or manual.

---

## SBOM

| Criterion | What to Assess |
|-----------|----------------|
| Presence | CycloneDX, SPDX, or equivalent; where generated (CI, build, scanner) |
| Format | JSON vs XML; schema version |
| Completeness | Direct vs transitive; depth; dev vs prod deps |
| Accuracy | Freshness; sync with lockfile; known gaps |
| Automation | Generated in CI; not manual; consumed downstream |

---

## Provenance

| Criterion | What to Assess |
|-----------|----------------|
| Build provenance | Who built; when; from what source |
| SLSA level | L0–L4 where applicable |
| Attestation | in-toto; predicate types; storage |
| Verification | Verification in deploy pipeline |
| Reproducibility | Deterministic builds; hermetic; source → artifact linkage |

---

## Signing & Verification

| Criterion | What to Assess |
|-----------|----------------|
| Tool | Cosign, sigstore, Notary, GPG |
| Key management | Key storage; rotation; access |
| Verification | Verification at consumption; policy enforcement |
| Trust model | Keyless (Sigstore) vs key-based; key distribution |

---

## Dependency Traceability

| Criterion | What to Assess |
|-----------|----------------|
| Pinning | Lockfiles; exact versions; hashes |
| Source | Repo; registry; checksums |
| Transitive | Full tree; known unknowns |

---

## Registry / Source Trust

| Criterion | What to Assess |
|-----------|----------------|
| Registry | Trusted registries; private vs public |
| Origin | Image/source origin; digest pinning |
| Tampering | Digest pinning; signing; verification before pull |

---

## What “Good” vs “Weak” Looks Like

| Area | Good | Weak |
|------|------|------|
| SBOM | CycloneDX/SPDX in CI; direct + transitive; consumed by vuln scanner | No SBOM; manual; dev-only |
| Provenance | SLSA L2+; in-toto attestations; verified at deploy | No provenance; opaque builds |
| Signing | Cosign/sigstore; verification in pipeline; policy enforced | No signing; no verification |
| Dependencies | Lockfiles; pinned; SBOM covers transitive | Unpinned; no lockfile; unknown transitive |
| Registry | Digest pinning; signed images; private registry | `latest` tags; unsigned; untrusted sources |

---

## Compliance Mapping (NIST 800-53)

| Control | Supply chain relevance |
|---------|------------------------|
| SA-3 | Development process; supply chain in design |
| SA-8 | Security engineering; integrity |
| SA-10 | Developer config management |
| SA-11 | Developer security testing |
| SA-15 | Development process, standards, tools |
| SA-22 | Unsupported components |
| SI-7 | Software, firmware, information integrity |

See [docs/COMPLIANCE-CONTROL-MAP.md](../../docs/COMPLIANCE-CONTROL-MAP.md) for full mapping.
