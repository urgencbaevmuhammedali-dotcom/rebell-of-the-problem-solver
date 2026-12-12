from datetime import date

import pytest

from rebell import cli, report, storage


@pytest.fixture
def data_file(tmp_path):
    return str(tmp_path / "blockers.json")


def test_add_blocker_stores_open_item(data_file):
    b = storage.add_blocker("Waiting for API key", "Ali", data_file, date(2026, 12, 1))
    assert b == {
        "id": 1,
        "text": "Waiting for API key",
        "owner": "Ali",
        "created": "2026-12-01",
        "status": "open",
    }
    assert storage.load(data_file) == [b]


def test_list_hides_resolved_unless_all(data_file):
    storage.add_blocker("one", "Ali", data_file)
    storage.add_blocker("two", "Bo", data_file)
    storage.resolve_blocker(1, data_file)
    assert [b["id"] for b in storage.list_blockers(path=data_file)] == [2]
    assert [b["id"] for b in storage.list_blockers(True, data_file)] == [1, 2]


def test_list_with_no_file_is_empty(data_file):
    assert storage.list_blockers(path=data_file) == []


def test_add_empty_text_is_rejected(data_file):
    with pytest.raises(storage.RebellError):
        storage.add_blocker("   ", path=data_file)


def test_resolve_unknown_id_is_rejected(data_file):
    with pytest.raises(storage.RebellError):
        storage.resolve_blocker(99, data_file)


def test_broken_json_gives_clear_error(data_file):
    with open(data_file, "w", encoding="utf-8") as f:
        f.write("{not json")
    with pytest.raises(storage.RebellError):
        storage.load(data_file)


def test_report_flags_stale_and_unowned():
    blockers = [
        {"id": 1, "text": "old", "owner": "Ali", "created": "2026-12-01", "status": "open"},
        {"id": 2, "text": "new", "owner": None, "created": "2026-12-11", "status": "open"},
        {"id": 3, "text": "done", "owner": "Ali", "created": "2026-12-01", "status": "resolved"},
    ]
    text = report.build_report(blockers, today=date(2026, 12, 12))
    assert "- #1 old (11 days) [STALE]" in text
    assert "- #2 new (1 day) [UNOWNED]" in text
    assert "done" not in text


def test_report_boundary_exactly_three_days_is_not_stale():
    blockers = [{"id": 1, "text": "x", "owner": "Ali", "created": "2026-12-09", "status": "open"}]
    text = report.build_report(blockers, today=date(2026, 12, 12))
    assert "[STALE]" not in text


def test_report_with_no_open_blockers():
    text = report.build_report([], today=date(2026, 12, 12))
    assert "No open blockers." in text


def test_cli_returns_error_code_for_bad_input(data_file, capsys):
    assert cli.main(["--file", data_file, "resolve", "5"]) == 1
    assert "error:" in capsys.readouterr().err


def test_report_uses_singular_for_one_day():
    # Regression test: the report used to print "1 days".
    blockers = [{"id": 1, "text": "x", "owner": "Ali", "created": "2026-12-11", "status": "open"}]
    text = report.build_report(blockers, today=date(2026, 12, 12))
    assert "(1 day)" in text
    assert "1 days" not in text


def test_report_custom_stale_threshold():
    blockers = [{"id": 1, "text": "x", "owner": "Ali", "created": "2026-12-11", "status": "open"}]
    today = date(2026, 12, 12)
    assert "[STALE]" in report.build_report(blockers, today=today, stale_days=0)
    assert "[STALE]" not in report.build_report(blockers, today=today, stale_days=1)


def test_cli_report_days_option(data_file, capsys):
    storage.add_blocker("very old", "Ali", data_file, date(2020, 1, 1))
    assert cli.main(["--file", data_file, "report"]) == 0
    assert "[STALE]" in capsys.readouterr().out
    assert cli.main(["--file", data_file, "report", "--days", "100000"]) == 0
    assert "[STALE]" not in capsys.readouterr().out


def test_cli_report_rejects_negative_days(data_file, capsys):
    assert cli.main(["--file", data_file, "report", "--days", "-1"]) == 1
    assert "--days must be 0 or more" in capsys.readouterr().err
