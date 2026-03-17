# FedRAMP / NIST / FISMA Compliance Evaluation

Evaluate **[TOOL/ARCHITECTURE]** for federal compliance readiness.

## Context

| Dimension | Value |
|-----------|-------|
| **Environment** | [e.g., FedRAMP Moderate, High; FISMA Moderate/High; IL2/IL4/IL5] |
| **Data sensitivity** | [e.g., CUI, PII, PHI, FOUO; classification level] |
| **Hosting model** | [e.g., FedRAMP-authorized cloud, GovCloud, on-prem, hybrid] |
| **Users** | [e.g., federal employees, contractors, citizens; count/scope] |
| **Integrations** | [e.g., IdP (CAC/PIV), SIEM, CMDB, ticketing] |

## Required Output

Produce a structured evaluation with the following sections:

### 1. Compliance Summary
- **FedRAMP readiness**: Ready / Partial / Not ready / Unknown
- **ATO risk**: Low / Medium / High / Critical
- **FISMA alignment**: Summary of alignment with FISMA requirements
- **Key blockers** (if any)

### 2. NIST 800-53 Control Mapping
Map the tool/architecture to NIST 800-53 Rev 5 control families. For each relevant family (AC, AU, IA, SC, SI, etc.):
- **Controls addressed** (by the tool or deployment)
- **Controls partially addressed** (with gaps)
- **Controls not addressed** (gaps requiring compensating controls)

### 3. Gaps
- List specific compliance gaps
- Categorize by: Technical, Process, Documentation, Configuration
- Severity: Critical / High / Medium / Low

### 4. Risks
- Compliance risks (e.g., audit findings, ATO delay)
- Operational risks (e.g., availability, data handling)
- Supply chain / third-party risks

### 5. Required Mitigations
- Prioritized list of mitigations to achieve compliance
- Effort estimate (low/medium/high) and ownership where applicable

### 6. Final Recommendation
- **Recommendation**: Proceed / Proceed with conditions / Pilot first / Do not proceed
- **Rationale**
- **Next steps** (concrete actions)

---

## Invocation

Replace the placeholders above with your specific values, then run this prompt through the evaluation agent or use it as input to an LLM for a compliance assessment.
