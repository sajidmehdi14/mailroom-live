# Tests for the report behind `uv run mailroom check <issue file>`.
# The cases and their answers were decided by the learner.
# Never change an expected answer to make a test pass.

from mailroom.checks import issue_check_report, issue_check_report_for_file
from mailroom.issue import parse_issue


def test_check_issue_01_says_subject_ok() -> None:
    assert issue_check_report_for_file("issues/issue-01.md") == ["Subject OK"]


def test_check_issue_with_no_subject_line_says_it_is_missing() -> None:
    issue_text: str = "Hello tea friends,\nNo subject line here.\n"
    assert issue_check_report(parse_issue(issue_text)) == ["Subject line is missing."]


def test_check_missing_issue_file_gives_friendly_message() -> None:
    assert issue_check_report_for_file("no/such/issue.md") == [
        "Could not find the file: no/such/issue.md",
        "Check the name and try again.",
    ]
