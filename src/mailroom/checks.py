"""Checks on an issue before it is sent. Each check returns a list of problems; [] means fine."""

from mailroom.issue import Issue, read_issue
from mailroom.subscribers import missing_file_message

SUBJECT_MAX_CHARACTERS: int = 50



def check_subject(issue: Issue) -> list[str]:
    # Returns the problems with the issue's subject; [] means it is fine.
    # parse_issue already removed spaces around the subject, so only spaces counts as empty.
    if not issue.has_subject_line:
        return ["Subject line is missing."]
    if issue.subject == "":
        return ["Subject is empty."]
    if len(issue.subject) > SUBJECT_MAX_CHARACTERS:
        return [
            "Subject is too long: "
            + str(len(issue.subject))
            + " characters (max "
            + str(SUBJECT_MAX_CHARACTERS)
            + ")."
        ]
    return []


def issue_check_report(issue: Issue) -> list[str]:
    # The lines `uv run mailroom check` prints: every problem, or "Subject OK" if there are none.
    problems: list[str] = check_subject(issue)
    if problems == []:
        return ["Subject OK"]
    return problems


def issue_check_report_for_file(path: str) -> list[str]:
    # Read the issue file and return its report, or a friendly message if it does not exist.
    try:
        issue: Issue = read_issue(path)
    except FileNotFoundError:
        return missing_file_message(path)
    return issue_check_report(issue)
