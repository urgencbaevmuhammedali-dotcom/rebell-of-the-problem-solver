"""JSON storage for blockers."""

import json
from datetime import date
from pathlib import Path

DEFAULT_FILE = "blockers.json"


class RebellError(Exception):
    """Raised for user-facing errors (bad input, broken data file)."""


def load(path=DEFAULT_FILE):
    """Return the list of blockers stored in *path* (empty if no file yet)."""
    p = Path(path)
    if not p.exists():
        return []
    try:
        data = json.loads(p.read_text(encoding="utf-8"))
    except json.JSONDecodeError as exc:
        raise RebellError(f"{path} is not valid JSON: {exc}") from exc
    if not isinstance(data, list):
        raise RebellError(f"{path} must contain a JSON list")
    return data


def save(blockers, path=DEFAULT_FILE):
    """Write *blockers* to *path* as readable JSON."""
    Path(path).write_text(
        json.dumps(blockers, indent=2, ensure_ascii=False) + "\n", encoding="utf-8"
    )


def add_blocker(text, owner=None, path=DEFAULT_FILE, today=None):
    """Add an open blocker and return it."""
    text = (text or "").strip()
    if not text:
        raise RebellError("blocker text must not be empty")
    blockers = load(path)
    new_id = max((b["id"] for b in blockers), default=0) + 1
    blocker = {
        "id": new_id,
        "text": text,
        "owner": owner or None,
        "created": (today or date.today()).isoformat(),
        "status": "open",
    }
    blockers.append(blocker)
    save(blockers, path)
    return blocker


def list_blockers(include_resolved=False, path=DEFAULT_FILE):
    """Return open blockers (and resolved ones if *include_resolved*)."""
    return [b for b in load(path) if include_resolved or b["status"] == "open"]


def resolve_blocker(blocker_id, path=DEFAULT_FILE):
    """Mark a blocker as resolved and return it."""
    blockers = load(path)
    for b in blockers:
        if b["id"] == blocker_id:
            b["status"] = "resolved"
            save(blockers, path)
            return b
    raise RebellError(f"no blocker with id {blocker_id}")
