"""Checks on an issue before it is sent. Each check returns a list of problems; [] means fine."""

from mailroom.issue import Issue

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
