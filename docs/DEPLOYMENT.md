# Deployment (GitOps / Kubernetes)

This document describes how to run the DevSecOps Tool Evaluation Agent in a GitOps-aligned or Kubernetes environment: config and code from Git, secrets from cluster/Secret manager, traceable outputs.

---

## 1. Config vs Secrets

| Type | Source | Example |
|------|--------|--------|
| **Non-sensitive config** | ConfigMap or env | `PROMPT_TEMPLATES_PATH`, `OUTPUT_DIRECTORY`, `DEFAULT_MODEL` |
| **Secrets** | Kubernetes Secret or vault | `OPENAI_API_KEY`, `GITLAB_TOKEN` |

- Do **not** put API keys or tokens in ConfigMaps or in the repo.
- Use one Secret for API/tokens and, if needed, a separate ConfigMap for paths and feature flags.

---

## 2. Environment Variables

| Variable | Required | Source | Description |
|----------|----------|--------|-------------|
| `OPENAI_API_KEY` | Yes (for OpenAI) | Secret | LLM API key |
| `API_KEY` | No (recommended for prod) | Secret | If set, `/api/v1/evaluate` requires `X-API-Key` header |
| `GITLAB_TOKEN` | No | Secret | GitLab API for repository context (Phase 2) |
| `PROMPT_TEMPLATES_PATH` | No | ConfigMap | Path to `prompts/` (default: `prompts`). Read by `config.py`. |
| `OUTPUT_DIRECTORY` | No | ConfigMap | Where to write `evaluations/` (default: `evaluations`). Read by `config.py`. |
| `DEFAULT_MODEL` | No | ConfigMap | LLM model override (default: `openai:gpt-4o`). |

Inject via:

```yaml
envFrom:
  - configMapRef:
      name: tool-eval-agent-config
  - secretRef:
      name: tool-eval-agent-secrets
```

---

## 3. Mounting Prompts from Git

To keep prompts as the authoritative baseline (GitOps):

1. **Option A – Git-synced volume**  
   Use Argo CD, Flux, or an init container to clone the repo (or a subpath like `devsecops-tool-eval-agent/prompts`) into a volume mounted at `prompts/`. The app reads from that path.

2. **Option B – ConfigMap from Git**  
   Build a ConfigMap from the `prompts/` directory (e.g. with Kustomize or a CI step) and mount it at `prompts/`. Updates are driven by Git commits and synced by GitOps.

3. **Option C – Embedded in image**  
   Bake `prompts/` into the container image from a specific tag. Less dynamic but still versioned and auditable.

---

## 4. Where to Store Evaluation Outputs

| Approach | Use case |
|----------|----------|
| **PVC** | Ephemeral or shared disk; back up to object storage or Git if you need long-term audit. |
| **Git repo** | Audit trail in version control; commit `evaluations/<evaluation_id>/*` to a branch or path. Use a dedicated repo or path per org policy. |
| **Object storage (S3/GCS)** | Large volume, retention policies. Align bucket lifecycle and access with audit requirements. |
| **Platform API** | Production integration; store via your platform API when integrated. |

Set `OUTPUT_DIRECTORY` (or `ToolEvalDependencies.output_directory`) to the chosen path. If writing to Git, use a sidecar or pipeline that commits after each run.

---

## 5. Example Kubernetes Snippets

**ConfigMap (non-sensitive):**

```yaml
apiVersion: v1
kind: ConfigMap
metadata:
  name: tool-eval-agent-config
data:
  PROMPT_TEMPLATES_PATH: "/app/prompts"
  OUTPUT_DIRECTORY: "/data/evaluations"
```

**Secret (sensitive – use your own secret store in production):**

```yaml
apiVersion: v1
kind: Secret
metadata:
  name: tool-eval-agent-secrets
type: Opaque
stringData:
  OPENAI_API_KEY: "sk-..."
  # API_KEY: "..."  # optional; if set, evaluate endpoint requires X-API-Key header
  # GITLAB_TOKEN: "glpat-..."  # optional
```

**Deployment (minimal):**

```yaml
apiVersion: apps/v1
kind: Deployment
metadata:
  name: tool-eval-agent
spec:
  template:
    spec:
      containers:
        - name: agent
          image: your-registry/tool-eval-agent:latest
          envFrom:
            - configMapRef:
                name: tool-eval-agent-config
            - secretRef:
                name: tool-eval-agent-secrets
          volumeMounts:
            - name: prompts
              mountPath: /app/prompts
              readOnly: true
            - name: evaluations
              mountPath: /data/evaluations
      volumes:
        - name: prompts
          configMap:
            name: tool-eval-agent-prompts
        - name: evaluations
          persistentVolumeClaim:
            claimName: tool-eval-agent-pvc
```

---

## 6. Health and Observability

- **Health**: `GET /api/v1/health` returns `{"status": "healthy", "agent": "tool_evaluation_agent"}`. Use for liveness/readiness.
- **Logging**: Ensure stdout/stderr are captured and retained. Optionally integrate Pydantic Logfire or your existing OTel pipeline.
- **Metrics**: Add Prometheus metrics (request count, latency, errors) if required for dashboards.

---

## 7. MCP (local / desktop clients)

For local use with MCP-compatible clients, the server runs over stdio. Configure your client to launch `uv run python -m tool_evaluation_agent.mcp_server` (see client documentation for JSON layout). The server loads `OPENAI_API_KEY` from `.env` via dotenv. No Kubernetes deployment is needed for MCP; it runs as a subprocess when the client invokes the tools.

---

## 8. References

- [docs/GITOPS-ALIGNMENT.md](GITOPS-ALIGNMENT.md) – How this repo aligns with GitOps principles.
- [docs/IDE-SETUP.md](IDE-SETUP.md) – Skills, practices, and MCP usage notes.
