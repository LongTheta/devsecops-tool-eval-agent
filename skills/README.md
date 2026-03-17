# Evaluation Skills

Cursor skills for AI-assisted evaluation workflows. Copy these to `~/.cursor/skills/` to use with Cursor.

## Skills in this repo

| Skill | Purpose |
|-------|---------|
| **pipeline-auditor** | Evaluate CI/CD pipelines, GitOps configs, and deployment workflows for security and compliance |
| **compliance-control-mapper** | Map tool or pipeline capabilities to NIST 800-53 control families |
| **sbom-provenance-reviewer** | Evaluate supply chain posture: SBOM, provenance, attestation, signing |

## Installation

```bash
# Copy a skill to your Cursor skills directory
cp -r skills/pipeline-auditor ~/.cursor/skills/
cp -r skills/compliance-control-mapper ~/.cursor/skills/
cp -r skills/sbom-provenance-reviewer ~/.cursor/skills/

# Reload Cursor to pick up new skills
```

On Windows (PowerShell):

```powershell
Copy-Item -Recurse skills\pipeline-auditor $env:USERPROFILE\.cursor\skills\
Copy-Item -Recurse skills\compliance-control-mapper $env:USERPROFILE\.cursor\skills\
Copy-Item -Recurse skills\sbom-provenance-reviewer $env:USERPROFILE\.cursor\skills\
```

## Companion skills (personal)

Tool Evaluator and Security Evaluator are documented in [docs/CURSOR-SETUP.md](../docs/CURSOR-SETUP.md). They live in `~/.cursor/skills/` and work alongside this project's MCP tools.
