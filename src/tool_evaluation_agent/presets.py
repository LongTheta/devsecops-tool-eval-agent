"""Evaluation presets for common environments. Pre-fill environment context."""

from typing import Any

PRESETS: dict[str, dict[str, Any]] = {
    "fedramp_moderate": {
        "environment": "FedRAMP Moderate",
        "compliance_constraints": "FedRAMP Moderate; NIST 800-53; RBAC; audit logging; secrets in vault",
        "integrations": "CAC/PIV IdP; SIEM; CMDB; ticketing",
        "data_sources": "CUI; PII where applicable",
        "hosting_model": "FedRAMP-authorized cloud or GovCloud",
    },
    "enterprise_internal": {
        "environment": "Enterprise internal",
        "compliance_constraints": "SOC2; internal security policy",
        "integrations": "SSO; SIEM; service catalog",
        "data_sources": "Internal; some PII",
        "hosting_model": "Cloud or on-prem",
    },
    "gitops_platform": {
        "environment": "Platform engineering; GitOps",
        "compliance_constraints": "Policy-as-code; audit trail for promotions",
        "integrations": "Argo CD, Flux; GitLab/GitHub; Vault; Prometheus",
        "data_sources": "Git repos; cluster state; metrics",
        "hosting_model": "Kubernetes; self-hosted or managed",
    },
}


def get_preset(name: str) -> dict[str, Any] | None:
    """Return preset by name, or None if not found."""
    return PRESETS.get(name)


def list_presets() -> list[str]:
    """Return available preset names."""
    return list(PRESETS.keys())
