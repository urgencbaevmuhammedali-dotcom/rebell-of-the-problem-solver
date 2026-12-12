"""Command-line interface: rebell add | list | resolve | report."""

import argparse
import sys

from . import report, storage


def build_parser():
    parser = argparse.ArgumentParser(
        prog="rebell", description="Team blocker tracker."
    )
    parser.add_argument("--file", default=storage.DEFAULT_FILE, help="data file")
    sub = parser.add_subparsers(dest="command", required=True)

    p_add = sub.add_parser("add", help="record a new blocker")
    p_add.add_argument("text")
    p_add.add_argument("--owner")

    p_list = sub.add_parser("list", help="show blockers")
    p_list.add_argument("--all", action="store_true", help="include resolved")

    p_res = sub.add_parser("resolve", help="mark a blocker as resolved")
    p_res.add_argument("id", type=int)

    p_rep = sub.add_parser("report", help="print a Markdown stand-up report")
    p_rep.add_argument(
        "--days",
        type=int,
        default=report.STALE_DAYS,
        help="flag blockers older than this many days (default: %(default)s)",
    )
    return parser


def main(argv=None):
    args = build_parser().parse_args(argv)
    try:
        if args.command == "add":
            b = storage.add_blocker(args.text, args.owner, args.file)
            print(f"Added #{b['id']}: {b['text']}")
        elif args.command == "list":
            items = storage.list_blockers(args.all, args.file)
            if not items:
                print("No blockers.")
            for b in items:
                owner = b["owner"] or "unowned"
                print(f"#{b['id']} [{b['status']}] {b['text']} ({owner}, {b['created']})")
        elif args.command == "resolve":
            b = storage.resolve_blocker(args.id, args.file)
            print(f"Resolved #{b['id']}: {b['text']}")
        elif args.command == "report":
            if args.days < 0:
                raise storage.RebellError("--days must be 0 or more")
            blockers = storage.load(args.file)
            print(report.build_report(blockers, stale_days=args.days), end="")
    except storage.RebellError as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
