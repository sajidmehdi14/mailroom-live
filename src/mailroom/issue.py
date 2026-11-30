"""The issue (one newsletter): reading an issue file into an Issue object.

An issue file starts with header lines ("Subject: ...", "Preview: ..."),
then a blank line, then the body. See issues/issue-01.md.
"""


class Issue:
    def __init__(self, subject: str, preview: str, body: str, has_subject_line: bool) -> None:
        self.subject: str = subject
        self.preview: str = preview
        self.body: str = body
        # False when the file had no "Subject:" line at all (not the same as an empty subject).
        self.has_subject_line: bool = has_subject_line
        # Every word in the body that starts with "https://", worked out once, here.
        self.links: list[str] = [word for word in body.split() if word.startswith("https://")]

    def personalize(self, first_name: str) -> Issue:
        # A NEW Issue with {{first_name}} filled in. This Issue is left unchanged,
        # so the same issue can be personalized for every subscriber.
        # Other placeholders, like {{unsubscribe_url}}, are left as they are.
        return Issue(
            self.subject.replace("{{first_name}}", first_name),
            self.preview.replace("{{first_name}}", first_name),
            self.body.replace("{{first_name}}", first_name),
            self.has_subject_line,
        )


def parse_issue(text: str) -> Issue:
    # Header lines come first; the body is everything after them and the blank line.
    lines: list[str] = text.splitlines()
    subject: str = ""
    preview: str = ""
    has_subject_line: bool = False
    index: int = 0
    while index < len(lines) and (lines[index].startswith("Subject:") or lines[index].startswith("Preview:")):
        if lines[index].startswith("Subject:"):
            subject = lines[index][len("Subject:"):].strip()
            has_subject_line = True
        else:
            preview = lines[index][len("Preview:"):].strip()
        index += 1
    while index < len(lines) and lines[index] == "":  # skip the blank line(s) after the headers
        index += 1
    body: str = "\n".join(lines[index:])  # put the body lines back together, one per line
    return Issue(subject, preview, body, has_subject_line)


def read_issue(path: str) -> Issue:
    with open(path, encoding="utf-8") as file:
        text: str = file.read()
    return parse_issue(text)
