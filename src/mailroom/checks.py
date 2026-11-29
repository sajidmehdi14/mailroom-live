"""Checks on an issue before it is sent. Each check returns a list of problems; [] means fine."""

SUBJECT_MAX_CHARACTERS: int = 50



def check_subject(issue_text: str) -> list[str]:
    # Returns the problems with the issue's "Subject:" line; [] means it is fine.
    # Spaces around the subject are ignored, so a subject of only spaces is empty.
    for line in issue_text.splitlines():
        if line.startswith("Subject:"):
            subject: str = line[len("Subject:"):].strip()
            if subject == "":
                return ["Subject is empty."]
            if len(subject) > SUBJECT_MAX_CHARACTERS:
                return [
                    "Subject is too long: "
                    + str(len(subject))
                    + " characters (max "
                    + str(SUBJECT_MAX_CHARACTERS)
                    + ")."
                ]
            return []
    return ["Subject line is missing."]

