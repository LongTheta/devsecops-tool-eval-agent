---
name: compliance-control-mapper
description: Maps tool or pipeline capabilities to NIST 800-53 control families, FedRAMP considerations, and FISMA-oriented governance. Use when the user asks to map controls, assess compliance posture, identify control gaps, or prepare for FedRAMP/FISMA evaluation.
---

# Compliance Control Mapper

Maps tool or pipeline capabilities to NIST 800-53 Rev 5 control families. Supports engineering analysis and gap identification. **Not a substitute for formal compliance determination.**

## When to Use

- Map a tool or pipeline to NIST 800-53 controls
- Assess compliance posture for FedRAMP or FISMA
- Identify control gaps and compensating controls
- Prepare for compliance evaluation or ATO

## Control Families (NIST 800-53)

| Family | Focus |
|--------|-------|
| **AC** | Access Control |
| **AU** | Audit and Accountability |
| **CM** | Configuration Management |
| **IA** | Identification and Authentication |
| **IR** | Incident Response |
| **RA** | Risk Assessment |
| **SA** | System and Services Acquisition |
| **SC** | System and Communications Protection |
| **SI** | System and Information Integrity |

## Output Structure

```markdown
## 1. Control Family Mapping
| Family | Addressed | Partially | Not Addressed | Notes |

## 2. Capability-to-Control Mapping
| Capability | Family | Controls | Gap |

## 3. Gaps and Compensating Controls
- Critical gaps
- High-priority gaps
- Compensating controls

## 4. FedRAMP / FISMA Considerations
- Readiness
- Blockers
- Recommendations

## 5. Disclaimer
[Include: Not a formal compliance assessment. Formal authorization requires assessor review.]
```

## Guidelines

- Be precise: cite specific controls (e.g., AU-2, AU-6) where applicable.
- Distinguish "Addressed" vs "Partially Addressed" vs "Not Addressed."
- Do not overclaim compliance; emphasize engineering analysis and gap identification.
- Reference [docs/COMPLIANCE-CONTROL-MAP.md](../../docs/COMPLIANCE-CONTROL-MAP.md) for full mapping.

---

## Invocation Prompt Template

Use the template in [prompt-template.md](prompt-template.md).
