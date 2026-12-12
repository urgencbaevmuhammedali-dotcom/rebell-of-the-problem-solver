# Proposal: Rebell of the Problem Solver

Author: Muxammadeli Urgenchbaev (@urgencbaevmuhammedali-dotcom)
Project: rebell-of-the-problem-solver (MIT), issue #1
Option: own project (Option 2)

## Problem

Small student and hobby teams struggle to see problems early because blockers
live in chat messages and people's heads. This matters because a blocker that
nobody owns and nobody re-checks silently delays the whole team (typical case:
"I'm waiting for X" stays unnoticed for days). I will build a small command-line
tool, "rebell", where a team records blockers in one shared file, sees which
ones are stale or unowned, and prints a ready-to-paste stand-up report. I will
document it and test it, delivered as a pull request.

## Users and stakeholders

- Users: student project teams of 2-6 people, small open-source maintainers.
- Decision makers: me (maintainer), my instructor (approves scope and grades),
  a classmate (reviews my PR).
- Why "Rebel": the team rebels together against problems by catching them
  before they grow.

## Objective (SMART)

By December 25, deliver a working `rebell` CLI (commands `add`, `list`,
`resolve`, `report`) for issue #1, with at least 5 pytest tests and README
documentation, in one pull request, and write one review on a classmate's PR.

## Requirements

Functional:
- `rebell add "text" --owner NAME` stores a blocker with id, date and status "open".
- `rebell list` shows open blockers; `--all` also shows resolved ones.
- `rebell resolve ID` marks a blocker as resolved.
- `rebell report` prints a Markdown stand-up report and flags blockers that are
  older than 3 days or have no owner.

Non-functional:
- Python 3.10+, standard library only (no new dependencies).
- Data stored in one human-readable JSON file that the team shares through Git.
- Clear error messages for bad input (empty text, unknown ID, broken file).

## Scope

IN: the four commands, JSON storage, tests, README section with a runnable
example, docstrings, MIT license.
OUT: GUI or web app, server or database, notifications, multi-language, AI features.

## Deliverables

- A: code on a feature branch, linked to issue #1, 5+ clear commits, PR with "Closes #1".
- B: README with setup, usage, example output, and how to run tests.
- C: 5+ pytest tests (normal case, edge case such as empty list, bad input such as
  empty text or unknown ID), plus regression tests for any bug I fix.
- D: GitHub review on a classmate's PR with 5+ line comments (at least 1 praise)
  and a decision.

## Planned issues

1. #1 Add core CLI: add, list, resolve
2. #2 Add report command with stale and unowned flags
3. #3 Write README with runnable example
4. #4 Add pytest tests (5+)
5. #5 (Could-have) `--days N` option to change the stale threshold

## Timeline

Milestones
- Dec 12  Proposal written and sent for approval (late vs. Dec 11 plan)
- Dec 14  Repo, LICENSE, issues, feature branch, draft PR with first working code (A)
- Dec 18  Tests (C) and documentation (B) added
- Dec 21  Review written on a classmate's PR (D)
- Dec 25  Feedback fixed, final submission

Risks and plan B
- Proposal approval is delayed -> start the repo and issues anyway, scope is small.
- Feature too big -> drop `report` flags and the `--days` option (Could-have), keep add/list/resolve.
- No classmate PR assigned in time -> ask the instructor on Dec 18 for an assignment.

## AI use disclosure

Planning help came from an AI assistant. I will state any AI use in the PR description.
