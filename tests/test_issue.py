# Tests for the Issue class. The cases and their answers were decided by the
# learner. Never change an expected answer to make a test pass.

from mailroom.issue import Issue, read_issue

ISSUE_01_PATH: str = "issues/issue-01.md"


def test_issue_01_has_one_link() -> None:
    issue: Issue = read_issue(ISSUE_01_PATH)
    assert issue.links == ["https://kettlebird.example/steep-club"]


def test_personalize_puts_first_name_where_placeholder_was() -> None:
    personalized: Issue = read_issue(ISSUE_01_PATH).personalize("Ayesha")
    assert "Hi Ayesha," in personalized.body
    assert "{{first_name}}" not in personalized.body


def test_personalize_leaves_unsubscribe_url_as_it_is() -> None:
    personalized: Issue = read_issue(ISSUE_01_PATH).personalize("Ayesha")
    assert "Unsubscribe: {{unsubscribe_url}}" in personalized.body
