"""Simple evaluation history: list and index evaluation outputs."""

from pathlib import Path

from tool_evaluation_agent.config import get_output_directory


def list_evaluations(
    output_directory: Path | None = None,
    tool_name_filter: str | None = None,
    limit: int = 50,
) -> list[dict]:
    """
    List evaluation runs from the output directory.

    Returns list of dicts with: evaluation_id, timestamp, path, tool_name (extracted).
    Sorted by timestamp descending (newest first).
    """
    out_dir = output_directory or get_output_directory()
    if not out_dir.exists():
        return []

    entries: list[dict] = []
    for path in out_dir.iterdir():
        if not path.is_dir():
            continue
        eval_id = path.name
        # Format: toolname_YYYYMMDD_HHMMSS
        parts = eval_id.rsplit("_", 2)
        if len(parts) >= 3:
            tool_name = parts[0].replace("-", " ")
            try:
                ts = f"{parts[1]}_{parts[2]}"
            except (IndexError, ValueError):
                ts = ""
        else:
            tool_name = eval_id
            ts = ""

        if tool_name_filter and tool_name_filter.lower() not in tool_name.lower():
            continue

        metadata_path = path / "metadata.json"
        if metadata_path.exists():
            import json

            try:
                meta = json.loads(metadata_path.read_text(encoding="utf-8"))
                ts = meta.get("start_time", ts)
            except (json.JSONDecodeError, OSError):
                pass

        entries.append({
            "evaluation_id": eval_id,
            "tool_name": tool_name,
            "timestamp": ts,
            "path": str(path),
        })

    # Sort by timestamp descending (newest first)
    entries.sort(key=lambda e: e["timestamp"], reverse=True)
    return entries[:limit]
