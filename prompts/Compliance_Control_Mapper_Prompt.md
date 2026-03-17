# Compliance Control Mapper

Map the following **[TOOL or PIPELINE]** to NIST 800-53 Rev 5 control families. This supports engineering analysis and gap identification. **Not a substitute for formal compliance determination.**

## Context

- **Target:** [Tool name or pipeline/config description]
- **Environment:** [e.g., FedRAMP Moderate, FISMA Moderate, general enterprise]
- **Known capabilities:** [List key capabilities or paste relevant config]

## Required Output

Produce a structured mapping:

### 1. Control Family Mapping

For each relevant NIST 800-53 family (AC, AU, CM, IA, IR, RA, SA, SC, SI), indicate:

| Family | Addressed | Partially Addressed | Not Addressed | Notes |
|--------|-----------|---------------------|---------------|-------|
| AC | | | | |
| AU | | | | |
| CM | | | | |
| IA | | | | |
| IR | | | | |
| RA | | | | |
| SA | | | | |
| SC | | | | |
| SI | | | | |

### 2. Capability-to-Control Mapping

| Capability | Control family | Relevant controls | Gap |
|------------|-----------------|-------------------|-----|
| [List capability] | [e.g., AU] | [e.g., AU-2, AU-6] | [Full / Partial / None] |

### 3. Gaps and Compensating Controls

- **Critical gaps:** [List]
- **High-priority gaps:** [List]
- **Compensating controls:** [List where applicable]

### 4. FedRAMP / FISMA Considerations

- **FedRAMP readiness:** [Ready / Partial / Not ready / Unknown]
- **Key blockers:** [List]
- **Recommendations:** [Prioritized actions]

### 5. Disclaimer

Include: *This mapping supports engineering analysis. It is not a formal compliance assessment. Formal authorization requires assessor review.*

---

## Reference

See [docs/COMPLIANCE-CONTROL-MAP.md](../docs/COMPLIANCE-CONTROL-MAP.md) for control family descriptions and tool/pipeline relevance.
