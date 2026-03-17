# Compliance Control Map

Reference for mapping tool and pipeline capabilities to NIST 800-53 Rev 5 control families. Supports engineering analysis and gap identification. **Not a substitute for formal compliance determination or assessor judgment.**

---

## Disclaimer

This document provides engineering-oriented guidance for mapping capabilities to control areas. It does not:

- Constitute a formal compliance assessment
- Replace FedRAMP, FISMA, or other authorization processes
- Guarantee control satisfaction
- Serve as legal or regulatory advice

Use it to inform design decisions, identify gaps, and prioritize remediation. Formal compliance requires assessor review and authorization.

---

## NIST 800-53 Control Family Mapping

### AC – Access Control

| Control area | Tool/pipeline relevance | Example capabilities |
|--------------|--------------------------|------------------------|
| AC-2 Account Management | User/service account lifecycle | RBAC, SSO, account provisioning |
| AC-3 Access Enforcement | Access decisions | RBAC, ABAC, policy enforcement |
| AC-6 Least Privilege | Minimal permissions | Role design, pipeline runner scope |
| AC-17 Remote Access | Remote access controls | VPN, bastion, zero trust |
| AC-18 Wireless Access | Wireless controls | N/A for most pipelines |

**Pipeline focus:** Pipeline runner permissions, service account scope, least-privilege job design.

---

### AU – Audit and Accountability

| Control area | Tool/pipeline relevance | Example capabilities |
|--------------|--------------------------|------------------------|
| AU-2 Auditable Events | What is logged | Pipeline runs, approvals, deployments |
| AU-3 Content of Audit Records | Log content | Timestamp, actor, action, outcome |
| AU-6 Audit Review | Log review | SIEM integration, alerting |
| AU-9 Protection of Audit Information | Log protection | Tamper resistance, retention |
| AU-12 Audit Generation | Audit record generation | Audit log export, retention |

**Pipeline focus:** Pipeline run logs, approval audit trail, deployment history, log retention and export.

---

### CM – Configuration Management

| Control area | Tool/pipeline relevance | Example capabilities |
|--------------|--------------------------|------------------------|
| CM-2 Baseline Configuration | Config baseline | IaC, Git as source of truth |
| CM-3 Configuration Change Control | Change control | MR/PR, approval workflows |
| CM-4 Impact Analyses | Change impact | Pre-deploy validation, canary |
| CM-5 Access Restrictions | Config access | Git permissions, branch protection |
| CM-8 System Component Inventory | Inventory | SBOM, asset inventory |

**Pipeline focus:** GitOps, IaC, drift detection, change approval, config versioning.

---

### IA – Identification and Authentication

| Control area | Tool/pipeline relevance | Example capabilities |
|--------------|--------------------------|------------------------|
| IA-2 Identification and Authentication | Auth mechanisms | MFA, OIDC, SAML, CAC/PIV |
| IA-4 Identifier Management | ID lifecycle | Service account management |
| IA-5 Authenticator Management | Credential management | Secrets management, rotation |
| IA-8 Identification and Authentication (Non-Org Users) | External user auth | Federated identity |

**Pipeline focus:** Pipeline identity, service accounts, secrets handling, MFA for approvals.

---

### IR – Incident Response

| Control area | Tool/pipeline relevance | Example capabilities |
|--------------|--------------------------|------------------------|
| IR-4 Incident Handling | Incident handling | Runbook, escalation, rollback |
| IR-5 Incident Monitoring | Monitoring | Pipeline failure alerting |
| IR-6 Incident Reporting | Reporting | Failure notifications, ticketing |

**Pipeline focus:** Pipeline failure handling, rollback procedures, alerting, incident reporting.

---

### RA – Risk Assessment

| Control area | Tool/pipeline relevance | Example capabilities |
|--------------|--------------------------|------------------------|
| RA-3 Risk Assessment | Risk assessment | Vulnerability scanning, risk scoring |
| RA-5 Vulnerability Scanning | Vulnerability management | SAST, DAST, container scanning |
| RA-10 Threat Hunting | Threat hunting | Anomaly detection, audit analysis |

**Pipeline focus:** CVE scanning in CI, risk scoring, vulnerability remediation workflow.

---

### SA – System and Services Acquisition

| Control area | Tool/pipeline relevance | Example capabilities |
|--------------|--------------------------|------------------------|
| SA-3 Development Process | SDLC | CI/CD, code review, testing |
| SA-8 Security Engineering | Security in design | Secure-by-default, hardening |
| SA-10 Developer Configuration Management | Dev config | Repo security, branch protection |
| SA-11 Developer Security Testing | Security testing | SAST, DAST, SCA in pipeline |
| SA-15 Development Process, Standards, and Tools | Dev standards | Pipeline standards, tooling |
| SA-22 Unsupported System Components | Unsupported components | Dependency lifecycle, EOL |

**Pipeline focus:** Supply chain security, SBOM, provenance, dependency hygiene, third-party risk.

---

### SC – System and Communications Protection

| Control area | Tool/pipeline relevance | Example capabilities |
|--------------|--------------------------|------------------------|
| SC-7 Boundary Protection | Network boundaries | Pipeline segmentation, egress |
| SC-8 Transmission Confidentiality | Encryption in transit | TLS, mTLS |
| SC-12 Cryptographic Key Establishment | Key management | Key rotation, HSM |
| SC-13 Cryptographic Protection | Encryption at rest | Data encryption, key storage |
| SC-28 Protection of Information at Rest | Data at rest | Encryption, retention |

**Pipeline focus:** Secrets encryption, TLS for pipeline communications, artifact encryption.

---

### SI – System and Information Integrity

| Control area | Tool/pipeline relevance | Example capabilities |
|--------------|--------------------------|------------------------|
| SI-2 Flaw Remediation | Patching | CVE remediation, dependency updates |
| SI-3 Malicious Code Protection | Malware protection | Container scanning, signature validation |
| SI-4 System Monitoring | Monitoring | Pipeline observability, alerting |
| SI-7 Software, Firmware, and Information Integrity | Integrity | Integrity checks, attestation |

**Pipeline focus:** Build integrity, attestation, signed artifacts, provenance.

---

## FedRAMP-Relevant Considerations

| Area | FedRAMP relevance |
|------|---------------------|
| Continuous monitoring | Required for ATO maintenance |
| Audit trail | Must support assessor review |
| Change control | Documented for config changes |
| Incident response | Incident handling procedures |
| Supply chain | SBOM, provenance, dependency hygiene |

---

## FISMA-Oriented Governance

| Area | FISMA relevance |
|------|---------------------|
| Risk management | Risk assessment and remediation |
| Security controls | NIST 800-53 control implementation |
| Continuous monitoring | Ongoing assessment |
| Authorization | ATO process and documentation |

---

## Usage

1. **Tool evaluation:** Map tool capabilities to control families above; identify gaps.
2. **Pipeline audit:** Assess pipeline against control areas; note partial vs full coverage.
3. **Gap analysis:** Use gaps to prioritize remediation and compensating controls.
4. **Documentation:** Reference this map in evaluation outputs; do not overclaim compliance.
