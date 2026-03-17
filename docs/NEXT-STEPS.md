# Next Steps: Architecture Evolution

This document describes the planned evolution of the DevSecOps Tool Evaluation Agent. Items below are **scaffolded and documented**—not fully implemented. Clear separation:

- **Implemented:** Current workflow, API, MCP, skills, logging
- **Planned:** OTel/Logfire, FedRAMP integration, SBOM MCP tool
- **Future:** Additional integrations, compliance evidence systems

---

## 1. Full Observability (OTel / Logfire)

### Goal

Evolve current `logging` into real observability: trace_id/span_id per run, step-level tracing, latency per stage, error tracking, model usage.

### Conceptual Architecture

```
┌─────────────────────────────────────────────────────────────────────────┐
│  API / MCP / Python                                                      │
│  → Create root span (trace_id, span_id)                                  │
└────────────────────────────────┬────────────────────────────────────────┘
                                 │
                                 ▼
┌─────────────────────────────────────────────────────────────────────────┐
│  workflow.py                                                             │
│  → Child spans: grading, assessment, in_house_summary                    │
│  → Attributes: tool_name, model, latency_ms, token_usage                 │
└────────────────────────────────┬────────────────────────────────────────┘
                                 │
                                 ▼
┌─────────────────────────────────────────────────────────────────────────┐
│  OTel SDK → Logfire / Jaeger / OTLP collector                            │
│  → Traces, spans, metrics exported                                       │
└─────────────────────────────────────────────────────────────────────────┘
```

### What to Add

| Layer | What |
|-------|------|
| **Root span** | One per evaluation run; `trace_id`, `span_id`; propagate to all child steps |
| **Step spans** | `execute_tool_grading`, `execute_grade_improvement_assessment`, `execute_in_house_summary` |
| **Attributes** | `tool_name`, `model`, `latency_ms`, `verdict`, `total_score`, `error` (if any) |
| **Model usage** | Token counts from Pydantic AI result (if exposed); attach to span |
| **Error tracking** | Record exception on span; set span status to ERROR |

### Where to Hook

| File | Hook point |
|------|------------|
| `workflow.py` | Wrap `execute_full_evaluation_workflow` in root span; wrap each `execute_*` in child span |
| `api.py` | Create root span at request entry; pass trace context to workflow |
| `mcp_server.py` | Same as API; root span per MCP tool invocation |

### Minimal Integration Example (Scaffold)

```python
# Future: tool_evaluation_agent/observability.py (not implemented)
# from opentelemetry import trace
# from opentelemetry.exporter.otlp.proto.grpc.trace_exporter import OTLPSpanExporter
# from opentelemetry.sdk.trace import TracerProvider
# from opentelemetry.sdk.trace.export import BatchSpanProcessor

# tracer = trace.get_tracer("tool_evaluation_agent", "0.1.0")

# async def execute_full_evaluation_workflow(...):
#     with tracer.start_as_current_span("evaluation_run") as span:
#         span.set_attribute("tool_name", tool_name)
#         span.set_attribute("model", model)
#         try:
#             # ... existing logic ...
#             span.set_attribute("verdict", evaluation.verdict)
#             span.set_attribute("total_score", evaluation.total_score)
#         except Exception as e:
#             span.record_exception(e)
#             span.set_status(Status(StatusCode.ERROR))
#             raise
```

### Dependencies (When Implemented)

- `opentelemetry-api`, `opentelemetry-sdk`
- `opentelemetry-exporter-otlp` or `logfire` (Pydantic’s observability layer)

---

## 2. FedRAMP Workflow Integration

### Goal

Wire compliance into execution: evaluations map to NIST control families; results feed API, MCP, and compliance evidence systems. Support a “compliance-aware evaluation mode.”

### Conceptual Architecture

```
┌─────────────────────────────────────────────────────────────────────────┐
│  API / MCP                                                               │
│  compliance_mode=True, required_controls=[SA-3, SA-10, SI-7, ...]       │
└────────────────────────────────┬────────────────────────────────────────┘
                                 │
                                 ▼
┌─────────────────────────────────────────────────────────────────────────┐
│  workflow.py + compliance layer                                          │
│  → Run standard evaluation                                               │
│  → Run Compliance Control Mapper (or use existing prompt)                 │
│  → Merge: evaluation + control mapping + gap analysis                    │
└────────────────────────────────┬────────────────────────────────────────┘
                                 │
                                 ▼
┌─────────────────────────────────────────────────────────────────────────┐
│  Output                                                                  │
│  → evaluation.md, assessment.md, summary.md                               │
│  → compliance_evidence.json (control mapping, gaps, readiness)            │
│  → Usable by ATO workflows, evidence systems                             │
└─────────────────────────────────────────────────────────────────────────┘
```

### Interface Concept

```python
# Future: optional parameters (not implemented)
async def execute_full_evaluation_workflow(
    tool_name: str,
    tool_description: str | None = None,
    deps: ToolEvalDependencies | None = None,
    model: str = "openai:gpt-4o",
    # Compliance-aware mode
    compliance_mode: bool = False,
    required_controls: list[str] | None = None,  # e.g. ["SA-3", "SA-10", "SI-7"]
    compliance_framework: str = "nist_800_53",   # or "fedramp_moderate"
) -> dict[str, Any]:
    # When compliance_mode=True:
    # 1. Run standard grading + assessment
    # 2. Run compliance mapping (Compliance Control Mapper prompt)
    # 3. Cross-reference required_controls with mapping
    # 4. Add compliance_evidence to results
```

### Where Control Mapping Fits

| Step | Role |
|------|------|
| **Grading** | Standard 7-dimension evaluation; Security & Compliance dimension already touches NIST |
| **Compliance mapping** | After grading; use `prompts/Compliance_Control_Mapper_Prompt.md` or skill; map capabilities → controls |
| **Gap analysis** | Compare `required_controls` to mapping; flag missing/partial |
| **Output** | `compliance_evidence.json`: control status, gaps, compensating controls |

### ATO Workflow Support

- **API:** Return `compliance_evidence` in response when `compliance_mode=True`
- **MCP:** Expose `evaluate_tool_compliance` tool with `required_controls`
- **Artifacts:** Write `compliance_evidence.json` to `evaluations/<id>/` for evidence packages

---

## 3. SBOM MCP Tool (Optional Advanced Capability)

### Goal

Allow agents (Cursor, Claude, etc.) to query SBOM posture programmatically via MCP. Input: SBOM file or artifact reference. Output: risk summary, missing components, vulnerability exposure, provenance gaps.

### Purpose

- Programmatic SBOM evaluation without manual prompt invocation
- Integration into CI/CD or agent workflows
- Reuse of SBOM/Provenance Reviewer logic in a tool-callable form

### Inputs

| Input | Description |
|-------|-------------|
| `sbom_path` or `sbom_content` | Path to CycloneDX/SPDX file, or inline JSON |
| `artifact_reference` | Optional: image digest, registry path (for context) |
| `context` | Optional: environment, registry, compliance target |

### Outputs

| Output | Description |
|--------|-------------|
| `risk_summary` | Overall posture: Strong | Moderate | High risk | Pilot only |
| `missing_components` | Gaps in SBOM (e.g., transitive deps, dev deps) |
| `vulnerability_exposure` | CVE count, severity breakdown (if derivable from SBOM + vuln DB) |
| `provenance_gaps` | Missing provenance, attestation, signing |
| `recommended_mitigations` | Prioritized actions |

### Integration with Existing Evaluator

- Reuse SBOM/Provenance Reviewer skill logic and criteria
- Parse SBOM (CycloneDX/SPDX) to extract components, dependencies
- Optionally call grype/Trivy for vuln data if available in environment
- Return structured output compatible with MCP tool response

### How Cursor / MCP Agents Would Call It

```
Tool: evaluate_sbom
Args: { "sbom_path": "sbom.json", "artifact_reference": "ghcr.io/org/app:v1.2.3" }
→ Returns: risk_summary, missing_components, vulnerability_exposure, provenance_gaps, recommended_mitigations
```

### Where It Fits in Architecture

```
┌─────────────────────────────────────────────────────────────────────────┐
│  MCP Server (FastMCP)                                                     │
│  Tools: evaluate_tool, compare_tools, evaluate_sbom (future)             │
└────────────────────────────────┬────────────────────────────────────────┘
                                 │
                                 ▼
┌─────────────────────────────────────────────────────────────────────────┐
│  SBOM evaluator (future module)                                          │
│  → Parse SBOM (CycloneDX/SPDX)                                            │
│  → Apply SBOM/Provenance Reviewer criteria                                │
│  → Optional: grype/Trivy for vuln data                                    │
│  → Return structured assessment                                           │
└─────────────────────────────────────────────────────────────────────────┘
```

### Stub (Not Implemented)

```python
# Future: tool_evaluation_agent/sbom_evaluator.py
# def evaluate_sbom(
#     sbom_path: str | None = None,
#     sbom_content: str | None = None,
#     artifact_reference: str | None = None,
#     context: dict | None = None,
# ) -> dict:
#     """Evaluate SBOM posture. Returns risk_summary, missing_components, etc."""
#     raise NotImplementedError("SBOM MCP tool not yet implemented")
```

---

## Summary

| Capability | Status | Location |
|------------|--------|----------|
| OTel / Logfire observability | Planned | `workflow.py`, `api.py`, `mcp_server.py` |
| FedRAMP workflow integration | Planned | `compliance_mode`, `required_controls`; `compliance_evidence.json` |
| SBOM MCP tool | Future | New MCP tool `evaluate_sbom`; new `sbom_evaluator` module |

Implement in this order for maximum impact: (1) Observability, (2) FedRAMP integration, (3) SBOM MCP tool.
