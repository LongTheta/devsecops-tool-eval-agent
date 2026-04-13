# Skills (reference copies)

Agent skills for AI-assisted evaluation workflows. Copy these to your user skills directory (e.g. `~/.agent/skills/` — exact path depends on your AI coding assistant).

## Quick copy

```bash
# Example: Linux/macOS
mkdir -p ~/.agent/skills
cp -r skills/pipeline-auditor ~/.agent/skills/
cp -r skills/compliance-control-mapper ~/.agent/skills/
cp -r skills/sbom-provenance-reviewer ~/.agent/skills/

# Reload your editor or assistant so it picks up new skills
```

```powershell
# Example: Windows (PowerShell)
New-Item -ItemType Directory -Force -Path "$env:USERPROFILE\.agent\skills" | Out-Null
Copy-Item -Recurse skills\pipeline-auditor "$env:USERPROFILE\.agent\skills\"
Copy-Item -Recurse skills\compliance-control-mapper "$env:USERPROFILE\.agent\skills\"
Copy-Item -Recurse skills\sbom-provenance-reviewer "$env:USERPROFILE\.agent\skills\"
```

Tool Evaluator and Security Evaluator are documented in [docs/IDE-SETUP.md](../docs/IDE-SETUP.md). They typically live alongside your assistant’s global skills and work with this project’s MCP tools.
