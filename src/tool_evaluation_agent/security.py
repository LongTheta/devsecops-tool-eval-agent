"""Security utilities: path validation, input sanitization, and safe limits."""

import re
from pathlib import Path


# Input limits (prevent DoS and prompt overflow)
MAX_TOOL_NAME_LEN = 256
MAX_TOOL_DESCRIPTION_LEN = 2000
MAX_COMPARE_TOOLS = 5
MAX_DICT_ENTRIES = 20  # tool_descriptions dict

# Allowed model identifiers (prevent arbitrary model injection)
ALLOWED_MODELS = frozenset({
    "openai:gpt-4o",
    "openai:gpt-4o-mini",
    "openai:gpt-4-turbo",
    "openai:gpt-4",
    "openai:gpt-3.5-turbo",
})


def validate_tool_name(name: str) -> str:
    """Validate and sanitize tool name. Raises ValueError if invalid."""
    if not name or not name.strip():
        raise ValueError("tool_name cannot be empty")
    if len(name) > MAX_TOOL_NAME_LEN:
        raise ValueError(f"tool_name exceeds maximum length ({MAX_TOOL_NAME_LEN})")
    # Reject path separators and control chars
    if re.search(r'[/\\<>:"|?*\x00-\x1f]', name):
        raise ValueError("tool_name contains invalid characters")
    return name.strip()


def validate_tool_description(desc: str | None) -> str | None:
    """Validate tool description. Returns None if input is None."""
    if desc is None:
        return None
    if len(desc) > MAX_TOOL_DESCRIPTION_LEN:
        raise ValueError(
            f"tool_description exceeds maximum length ({MAX_TOOL_DESCRIPTION_LEN})"
        )
    return desc.strip() or None


def safe_evaluation_id(tool_name: str) -> str:
    """Generate a filesystem-safe evaluation ID from tool name."""
    # Keep alphanumeric, underscore, hyphen only
    safe = re.sub(r"[^\w\s-]", "", tool_name)
    safe = re.sub(r"[-\s]+", "_", safe).strip("_").lower()
    return safe[:64] if safe else "tool"


def resolve_output_directory(
    path: str | Path | None,
    base: Path,
    default: Path,
) -> Path:
    """
    Resolve output directory, ensuring it is within base (path traversal prevention).
    Raises ValueError if path escapes base.
    """
    if path is None or (isinstance(path, str) and not path.strip()):
        return default
    p = Path(path).expanduser().resolve()
    if not p.is_absolute():
        p = (base / p).resolve()
    try:
        p.relative_to(base)
    except ValueError:
        raise ValueError("output_directory must be within the base evaluations directory")
    return p


def validate_model(model: str) -> str:
    """Validate model is in allowlist. Raises ValueError if not allowed."""
    if model not in ALLOWED_MODELS:
        raise ValueError(
            f"model must be one of: {', '.join(sorted(ALLOWED_MODELS))}"
        )
    return model


def validate_compare_tools(tool_names: list[str]) -> list[str]:
    """Validate compare_tools input. Raises ValueError if invalid."""
    if len(tool_names) > MAX_COMPARE_TOOLS:
        raise ValueError(
            f"compare_tools accepts at most {MAX_COMPARE_TOOLS} tools"
        )
    if not tool_names:
        raise ValueError("tool_names cannot be empty")
    return [validate_tool_name(n) for n in tool_names]


def validate_tool_descriptions(
    descs: dict[str, str] | None,
) -> dict[str, str]:
    """Validate tool_descriptions dict. Raises ValueError if invalid."""
    if not descs:
        return {}
    if len(descs) > MAX_DICT_ENTRIES:
        raise ValueError(
            f"tool_descriptions cannot exceed {MAX_DICT_ENTRIES} entries"
        )
    return {
        validate_tool_name(k): validate_tool_description(v) or ""
        for k, v in descs.items()
    }
