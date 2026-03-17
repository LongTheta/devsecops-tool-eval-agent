# Compliance Control Mapper – Invocation Prompt Template

```
Map the following to NIST 800-53 control families:

**Target:** [Tool name or pipeline/config]
**Environment:** [e.g., FedRAMP Moderate, FISMA Moderate, enterprise]
**Known capabilities:** [List or paste relevant config]

Return:
- Control family mapping (AC, AU, CM, IA, IR, RA, SA, SC, SI)
- Capability-to-control mapping
- Gaps and compensating controls
- FedRAMP / FISMA considerations
- Disclaimer (not a formal compliance assessment)
```

## Example

```
Map the following to NIST 800-53 control families:

**Target:** Argo CD (GitOps deployment)
**Environment:** FedRAMP Moderate target
**Known capabilities:** RBAC, RBAC, audit logs, SSO, Git as source of truth, multi-cluster

Return:
- Control family mapping
- Capability-to-control mapping
- Gaps and compensating controls
- FedRAMP / FISMA considerations
- Disclaimer
```
