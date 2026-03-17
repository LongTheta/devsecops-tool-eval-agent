# Tool Comparison Matrix

**Scope:** Argo CD, Dagger, Go, Kratix, CUE, OpenFeature, Radius, Flux, Crossplane, Tekton, Trivy  
**Framework:** 7-dimension evaluation + operational/compliance lens  
**Note:** Tools serve different roles; comparison is across dimensions, not head-to-head replacement.

---

## Primary Role

| Tool | Primary Role |
|------|--------------|
| **Argo CD** | GitOps continuous delivery for Kubernetes |
| **Flux** | GitOps continuous delivery for Kubernetes |
| **Dagger** | Pipeline-as-code; CI/CD portability and reproducibility |
| **Tekton** | Kubernetes-native CI/CD |
| **Go** | Programming language and ecosystem for tooling, CLIs, services |
| **Kratix** | Platform-as-code; promise-based resource provisioning |
| **Crossplane** | Cloud-native control plane; infrastructure provisioning |
| **CUE** | Configuration language; schema, validation, templating |
| **OpenFeature** | Vendor-neutral feature flag SDK and specification |
| **Radius** | Application platform; recipes, environments, multi-cloud |
| **Trivy** | Vulnerability scanning; SBOM generation |

---

## Comparison by Dimension

| Dimension | Argo CD | Flux | Dagger | Tekton | Go | Kratix | Crossplane | CUE | OpenFeature | Radius | Trivy |
|-----------|---------|------|--------|--------|-----|--------|------------|-----|------------|--------|-------|
| **Maturity** | High | High | Growing | High | High | Earlier | High | Growing | Sandbox | Early | High |
| **Integration burden** | Low | Low | Medium | Medium | Low | Medium | Medium | Medium | Medium | Medium | Low |
| **Security/compliance posture** | Strong | Strong | Good | Good | Strong | Good | Good | Good | Provider-dep | Forming | Strong |
| **Hydration/readiness burden** | Low | Low | Medium | Medium | Low | Medium | Medium | Low | Medium | Medium | Low |
| **Operational complexity** | Medium | Medium | Medium | Medium | Low | Medium | Medium | Medium | Medium | Medium | Low |
| **Platform stack fit** | CD | CD | CI | CI | Impl | Platform | Platform | Config | App | App | Supply chain |

---

## Recommendation Level

| Tool | Recommendation | Rationale |
|------|----------------|----------|
| **Argo CD** | Strong fit | Mature GitOps; production-ready; ADOPT |
| **Flux** | Strong fit | Mature GitOps; modular; ADOPT |
| **Dagger** | Pilot first | Promising CI/CD modernization; validate integration |
| **Tekton** | Pilot first | K8s-native CI; assess vs Dagger, existing CI |
| **Go** | Strong fit | Mature; strong tooling; ADOPT for platform tooling |
| **Kratix** | Pilot first | Promising platform-as-code; earlier-stage |
| **Crossplane** | Strong fit | Mature infrastructure-as-K8s; ADOPT |
| **CUE** | Pilot first | Strong config validation; migration and adoption cost |
| **OpenFeature** | Pilot first | Vendor-neutral flags; ecosystem maturing |
| **Radius** | Pilot first | Emerging app platform; production maturity TBD |
| **Trivy** | Strong fit | SBOM, vuln scan; ADOPT for supply chain |

---

## Where They Fit in a Platform Stack

```
┌─────────────────────────────────────────────────────────────────┐
│  Application layer: OpenFeature (flags), Radius (app platform)    │
└─────────────────────────────────────────────────────────────────┘
┌─────────────────────────────────────────────────────────────────┐
│  Platform layer: Kratix, Crossplane, CUE                          │
└─────────────────────────────────────────────────────────────────┘
┌─────────────────────────────────────────────────────────────────┐
│  CD layer: Argo CD, Flux (GitOps)                                │
└─────────────────────────────────────────────────────────────────┘
┌─────────────────────────────────────────────────────────────────┐
│  CI layer: Dagger, Tekton (pipelines)                             │
└─────────────────────────────────────────────────────────────────┘
┌─────────────────────────────────────────────────────────────────┐
│  Supply chain: Trivy (SBOM, vuln scan)                           │
└─────────────────────────────────────────────────────────────────┘
┌─────────────────────────────────────────────────────────────────┐
│  Implementation: Go (tooling, CLIs, services)                    │
└─────────────────────────────────────────────────────────────────┘
```

---

## Use Case Summary

| Use case | Best fit | Alternative |
|----------|----------|--------------|
| GitOps CD for Kubernetes | Argo CD, Flux | — |
| Pipeline-as-code, local/CI parity | Dagger | Tekton |
| K8s-native CI | Tekton | Dagger |
| Build CLIs, services, platform tooling | Go | Python, Rust |
| Platform-as-code, self-service resources | Kratix | Crossplane |
| Infrastructure provisioning | Crossplane | Kratix |
| Config validation, K8s manifest generation | CUE | Kustomize + schema |
| Vendor-neutral feature flags | OpenFeature | LaunchDarkly, flagd |
| Application platform, multi-cloud | Radius | Raw K8s + Helm |
| Supply chain / SBOM / vuln scan | Trivy | Grype, Syft |

---

## Source Evaluations

- [Argo CD](argo-cd-tool-evaluation.md) | [GitOps review](argo-cd-gitops-review.md) | [Compliance mapping](compliance-mapping-example.md)
- [Flux](flux-tool-evaluation.md)
- [Dagger](dagger-tool-evaluation.md)
- [Tekton](tekton-tool-evaluation.md)
- [Go](go-tool-evaluation.md)
- [Kratix](kratix-tool-evaluation.md)
- [Crossplane](crossplane-tool-evaluation.md)
- [CUE](cue-tool-evaluation.md)
- [OpenFeature](openfeature-tool-evaluation.md)
- [Radius](radius-tool-evaluation.md)
- [Trivy](tool-evaluation-example.md) | [Supply chain review](trivy-supply-chain-review.md)
