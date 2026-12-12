# Rebell of the Problem Solver

A small command-line tool for teams: record blockers in one shared file, see
which ones are still open, and resolve them. The data lives in a plain JSON
file (`blockers.json`) that the team shares through Git.

Status: work in progress. Core commands (`add`, `list`, `resolve`) are in the
first pull request; `report` and tests come next. See [PROPOSAL.md](PROPOSAL.md).

## Setup

Requires Python 3.10 or newer. No dependencies.

```bash
git clone https://github.com/urgencbaevmuhammedali-dotcom/rebell-of-the-problem-solver.git
cd rebell-of-the-problem-solver
```

## Usage

```bash
python -m rebell add "Waiting for API key" --owner Ali
python -m rebell add "Unclear task"
python -m rebell resolve 1
python -m rebell list --all
```

Output:

```text
Added #1: Waiting for API key
Added #2: Unclear task
Resolved #1: Waiting for API key
#1 [resolved] Waiting for API key (Ali, 2026-12-12)
#2 [open] Unclear task (unowned, 2026-12-12)
```

Use `--file PATH` (before the command) to choose another data file.
Bad input (empty text, unknown id) prints `error: ...` and exits with code 1.

## License

MIT
# rebell-of-the-problem-solver
Team blocker tracker CLI (Introduction to Open Source final project)
