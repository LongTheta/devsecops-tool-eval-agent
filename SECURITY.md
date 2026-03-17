# Security Policy

## Supported Versions

Security updates are applied to the latest release. Upgrade to the latest version to receive fixes.

## Reporting a Vulnerability

If you discover a security vulnerability, please report it responsibly:

1. **Do not** open a public issue.
2. Email the maintainers or use your organization's secure disclosure process.
3. Include a description of the vulnerability, steps to reproduce, and potential impact.
4. Allow reasonable time for a fix before public disclosure.

## Security Measures in This Project

- **Secrets**: API keys and tokens are loaded from environment variables or `.env`; never from request bodies or config files in the repo.
- **Path validation**: Output directories are validated to prevent path traversal.
- **Input limits**: Tool names, descriptions, and list sizes are bounded to prevent DoS.
- **Error sanitization**: Internal errors are not exposed to clients; details are logged server-side.
- **API authentication**: When `API_KEY` is set, the evaluate endpoint requires the `X-API-Key` header.
- **Model allowlist**: MCP tools restrict the LLM model to a predefined allowlist.

## Recommendations

- Set `API_KEY` when deploying the FastAPI server.
- Use `GITLAB_TOKEN` from environment only (never from client requests).
- Run `uv pip audit` or `pip-audit` regularly to check dependencies.
- Enable pre-commit hooks (e.g., detect-secrets) to prevent accidental secret commits.
