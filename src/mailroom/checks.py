"""Checks on an issue before it is sent. Each check returns a list of problems; [] means fine."""

import unicodedata

from mailroom.issue import Issue, read_issue
from mailroom.subscribers import missing_file_message

SUBJECT_MAX_CHARACTERS: int = 50  # counted by screen width: see subject_width

ZERO_WIDTH_JOINER: str = "\u200d"  # invisible glue between parts of one emoji, e.g. 👨‍👩‍👧
VARIATION_SELECTOR: str = "\ufe0f"  # invisible "draw me as an emoji" marker
SKIN_TONE_FIRST: str = "\U0001f3fb"  # the five skin-tone modifiers, 🏻 to 🏿
SKIN_TONE_LAST: str = "\U0001f3ff"


def subject_width(text: str) -> int:
    # How many columns `text` takes on screen (the learner's rule):
    # a letter or space is 1; an emoji is 2, however many parts it is made of.
    # Parts glued onto the emoji before them add nothing: a skin tone, the
    # invisible markers, and anything joined on with the zero-width joiner.
    width: int = 0
    after_joiner: bool = False
    for char in text:
        if after_joiner:
            after_joiner = False  # this part is joined onto the emoji before it
        elif char == ZERO_WIDTH_JOINER:
            after_joiner = True
        elif char == VARIATION_SELECTOR or (char >= SKIN_TONE_FIRST and char <= SKIN_TONE_LAST):
            pass  # glued on, adds nothing
        elif unicodedata.east_asian_width(char) == "W" or unicodedata.east_asian_width(char) == "F":
            width += 2  # drawn wide, like an emoji
        else:
            width += 1
    return width



def check_subject(issue: Issue) -> list[str]:
    # Returns the problems with the issue's subject; [] means it is fine.
    # parse_issue already removed spaces around the subject, so only spaces counts as empty.
    if not issue.has_subject_line:
        return ["Subject line is missing."]
    if issue.subject == "":
        return ["Subject is empty."]
    if subject_width(issue.subject) > SUBJECT_MAX_CHARACTERS:
        return [
            "Subject is too long: "
            + str(subject_width(issue.subject))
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
