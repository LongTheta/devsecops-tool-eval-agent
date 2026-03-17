# Tool Evaluation: Dagger

**Evaluated:** Dagger — programmable CI/CD pipelines as code  
**Framework:** 7-dimension tool evaluation + Data Hydration + Supply chain lens  
**Date:** Sample evaluation

---

## Summary

Dagger provides pipeline-as-code with SDKs (Go, Python, Node, etc.), runs locally or in CI, and aims for local/CI parity. It uses a DAG execution model and container-based steps. **Recommendation: PILOT** for teams modernizing CI/CD — strong fit for reproducibility and portability; maturity and ecosystem integration are still evolving.

---

## Best Fit Use Cases

- Pipeline-as-code with version control and testability
- Local development parity with CI (run same pipeline locally)
- Reproducible, hermetic builds
- Teams migrating from YAML-heavy pipelines (GitHub Actions, GitLab CI) to code
- Supply chain–conscious builds (explicit steps, cache control)

---

## Evaluation Scorecard (1–10)

| Category | Score | Justification |
|----------|-------|---------------|
| Problem Fit | 8 | Addresses pipeline portability and reproducibility; clear value |
| Capability Fit | 7 | SDKs, DAG, caching; ecosystem still growing |
| Integration Fit | 7 | GitHub Actions, GitLab CI, generic CI; some custom integration work |
| Data Hydration & Readiness | 7 | Pipeline state is explicit; observability via Dagger Cloud (optional) |
| Security & Compliance | 7 | Hermetic execution; supply chain traceability; attestation emerging |
| Operational Fit | 6 | Newer; docs improving; operational patterns still forming |
| Cost & Risk | 8 | Apache 2.0; open core; Dagger Cloud optional |

**Total score:** 7.1 / 10  
**Final grade:** B-  
**Verdict:** PILOT

---

## Data Hydration & Integration Considerations

- **Readiness score:** 7/10
- **Key blockers:** Pipeline outputs and artifacts need explicit design for downstream consumers
- **Transformation effort:** Medium — migrate existing YAML to Dagger code
- **Correlation difficulty:** Low — DAG and step outputs are traceable
- **Timeline risk:** Medium — migration and team adoption

---

## Security & Supply Chain Considerations

- **Hermetic execution:** Container-based steps; explicit dependencies
- **Reproducibility:** Deterministic DAG; cache layers controllable
- **Attestation:** SLSA-style provenance possible; integration with cosign/sigstore evolving
- **Secrets:** Injected at runtime; no secrets in pipeline code
- **Compliance:** SA/SI controls benefit from reproducible builds; formal attestation tooling still maturing

---

## Operational Considerations

- **Local/CI parity:** Same pipeline runs locally and in CI — reduces "works on my machine"
- **Caching:** Built-in; can reduce build times significantly
- **Dagger Cloud:** Optional; observability and shared cache
- **Migration:** Moving from YAML to Dagger requires rewrite; incremental adoption possible

---

## Final Recommendation

**PILOT** — Dagger is promising for CI/CD modernization and supply chain–aware pipelines. Run a pilot on a non-critical pipeline; validate integration with existing CI (GitHub Actions, GitLab); assess attestation and SBOM integration before broader rollout.

---

## Next Steps

1. Pilot on one build/test pipeline; measure reproducibility and cache hit rates
2. Evaluate Dagger + cosign/sigstore for attestation
3. Assess Dagger Cloud vs self-hosted for observability
4. Document migration path from existing YAML pipelines
