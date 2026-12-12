"""Markdown stand-up report."""

from datetime import date

STALE_DAYS = 3


def age_in_days(blocker, today):
    """Return how many days ago *blocker* was created."""
    return (today - date.fromisoformat(blocker["created"])).days


def build_report(blockers, today=None, stale_days=STALE_DAYS):
    """Return a Markdown report of open blockers grouped by owner.

    A blocker is flagged [STALE] when it is older than *stale_days* days and
    [UNOWNED] when it has no owner.
    """
    today = today or date.today()
    open_items = [b for b in blockers if b["status"] == "open"]
    lines = [f"# Stand-up report ({today.isoformat()})", ""]
    if not open_items:
        lines.append("No open blockers.")
        return "\n".join(lines) + "\n"

    lines.append(f"Open blockers: {len(open_items)}")
    owners = sorted({b["owner"] for b in open_items if b["owner"]})
    groups = [(name, [b for b in open_items if b["owner"] == name]) for name in owners]
    unowned = [b for b in open_items if not b["owner"]]
    if unowned:
        groups.append(("Unowned", unowned))

    for name, items in groups:
        lines += ["", f"## {name}"]
        for b in items:
            age = age_in_days(b, today)
            flags = ""
            if age > stale_days:
                flags += " [STALE]"
            if not b["owner"]:
                flags += " [UNOWNED]"
            unit = "day" if age == 1 else "days"
            lines.append(f"- #{b['id']} {b['text']} ({age} {unit}){flags}")
    return "\n".join(lines) + "\n"
