# Tests for check_subject(issue). The cases and their answers were
# decided by the learner. Never change an expected answer to make a test pass.
#
# An issue's text has a "Subject:" line, like an email header.
# check_subject returns a list of problems; an empty list means the subject is fine.

from mailroom.checks import check_subject
from mailroom.issue import Issue, parse_issue


def issue_with_subject(subject: str) -> Issue:
    # A small issue whose Subject line holds `subject`.
    return parse_issue("Subject: " + subject + "\n\nHello tea friends,\nNews inside.\n")


def test_short_subject_has_no_problems() -> None:
    assert check_subject(issue_with_subject("The Steep Club opens Monday")) == []


def test_subject_of_exactly_50_characters_has_no_problems() -> None:
    subject: str = "Your Steep Club box ships on Monday with new teas."
    assert len(subject) == 50  # guards the case itself
    assert check_subject(issue_with_subject(subject)) == []


def test_subject_of_51_characters_is_too_long() -> None:
    subject: str = "Your Steep Club box ships on Monday with fresh teas"
    assert len(subject) == 51  # guards the case itself
    problems: list[str] = check_subject(issue_with_subject(subject))
    assert len(problems) == 1
    assert "too long" in problems[0]


def test_empty_subject_is_a_problem() -> None:
    problems: list[str] = check_subject(issue_with_subject(""))
    assert len(problems) == 1
    assert "empty" in problems[0]


def test_subject_of_only_spaces_counts_as_empty() -> None:
    problems: list[str] = check_subject(issue_with_subject("     "))
    assert len(problems) == 1
    assert "empty" in problems[0]


def test_missing_subject_line_is_a_problem() -> None:
    problems: list[str] = check_subject(parse_issue("Hello tea friends,\nNo subject line here.\n"))
    assert len(problems) == 1
    assert "missing" in problems[0]
