# Rebell of the Problem Solver

A small command-line tool for teams: record blockers in one shared file, see
which ones are still open, resolve them, and print a stand-up report. The data
lives in a plain JSON file (`blockers.json`) that the team shares through Git.

See [PROPOSAL.md](PROPOSAL.md) for the plan and scope.

## Setup

Requires Python 3.10 or newer. The tool has no dependencies; `pytest` is only
needed to run the tests.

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

Output (dates are the day you run it):

```text
Added #1: Waiting for API key
Added #2: Unclear task
Resolved #1: Waiting for API key
#1 [resolved] Waiting for API key (Ali, 2026-12-12)
#2 [open] Unclear task (unowned, 2026-12-12)
```

Use `--file PATH` (before the command) to choose another data file.
Bad input (empty text, unknown id) prints `error: ...` and exits with code 1.

### Stand-up report

```bash
python -m rebell --file demo.json add "Waiting for API key" --owner Ali
python -m rebell --file demo.json add "Unclear task"
python -m rebell --file demo.json report
```

Output:

```text
# Stand-up report (2026-12-12)

Open blockers: 2

## Ali
- #1 Waiting for API key (0 days)

## Unowned
- #2 Unclear task (0 days) [UNOWNED]
```

Open blockers older than 3 days are marked `[STALE]`; blockers without an owner
are marked `[UNOWNED]`. Use `report --days N` to change the 3-day threshold
(`N` must be 0 or more).

## Running the tests

```bash
pip install pytest
python -m pytest -q
```

Run the command from the repository root. All 14 tests should pass.

## License

MIT
