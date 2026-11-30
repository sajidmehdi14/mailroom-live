# Tests for the exit code `uv run mailroom ...` hands back: 0 = it worked, 1 = something went wrong.
# The cases were decided by the learner. Never change an expected answer to make a test pass.
# run() returns the code instead of exiting, so a plain assert can check it.

from datetime import date

from mailroom.commands import run

TODAY: date = date(2026, 11, 20)  # a fixed "today": nothing reads the real date


# ----- exit code 0: it worked -----


def test_check_good_issue_exits_0() -> None:
    assert run(["mailroom", "check", "issues/issue-01.md"], TODAY) == 0


def test_subscribers_exits_0() -> None:
    assert run(["mailroom", "subscribers"], TODAY) == 0


def test_next_send_with_good_run_date_exits_0() -> None:
    assert run(["mailroom", "next-send", "--run-date", "2026-11-20"], TODAY) == 0


def test_no_command_shows_usage_and_exits_0() -> None:
    assert run(["mailroom"], TODAY) == 0


# ----- exit code 1: something went wrong -----


def test_subscribers_missing_file_exits_1() -> None:
    assert run(["mailroom", "subscribers", "no/such/file.csv"], TODAY) == 1


def test_check_missing_file_exits_1() -> None:
    assert run(["mailroom", "check", "no/such/issue.md"], TODAY) == 1


def test_bad_run_date_exits_1() -> None:
    assert run(["mailroom", "next-send", "--run-date", "2026-13-01"], TODAY) == 1


def test_check_issue_with_problems_exits_1() -> None:
    assert run(["mailroom", "check", "tests/issues/no-subject.md"], TODAY) == 1
