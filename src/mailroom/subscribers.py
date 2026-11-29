"""Subscribers and dates: reading data/subscribers.csv, counting and reporting on it."""

from datetime import date, timedelta

# Columns: first_name,last_name,email,group,joined_on,consent
# so in each row: index 2 is the email, index 3 the group, index 4 joined_on.


def read_subscribers(path: str) -> str:
    # Return the whole file as one str. "with" closes the file for us.
    with open(path, encoding="utf-8") as file:
        text: str = file.read()
    return text



def subscriber_rows(text: str) -> list[list[str]]:
    # Turn the text into rows of fields, skipping the header and blank lines.
    lines: list[str] = text.splitlines()
    data_lines: list[str] = lines[1:]  # everything after line 0, the header
    return [line.split(",") for line in data_lines if line != ""]



def count_emails(text: str) -> int:
    emails: list[str] = [row[2] for row in subscriber_rows(text) if row[2] != ""]
    return len(emails)



def count_group_rows(text: str, group: str) -> int:
    in_group: list[list[str]] = [row for row in subscriber_rows(text) if row[3] == group]
    return len(in_group)



def subscriber_groups(text: str) -> list[str]:
    # Every group name that appears in the file, once each, in A-Z order.
    groups: list[str] = []
    for row in subscriber_rows(text):
        if row[3] not in groups:
            groups.append(row[3])
    return sorted(groups)



def subscriber_report(text: str) -> list[str]:
    # The total first, then one indented line per group with its count.
    lines: list[str] = ["Subscribers: " + str(count_emails(text))]
    for group in subscriber_groups(text):
        lines.append("  " + group + ": " + str(count_group_rows(text, group)))
    return lines



def subscriber_report_for_file(path: str) -> list[str]:
    # Read the file and return its report. If the file does not exist, Python
    # raises FileNotFoundError; "except" catches it and we return a friendly
    # message instead of crashing with a traceback.
    try:
        text: str = read_subscribers(path)
    except FileNotFoundError:
        return missing_file_message(path)
    return subscriber_report(text)



def missing_file_message(path: str) -> list[str]:
    return ["Could not find the file: " + path, "Check the name and try again."]



# ----- Dates -----
# Rule: the logic never reads today's date. The run date is always passed in;
# only mailroom.commands calls date.today().


def joined_within_days(text: str, run_date: date, days: int) -> int:
    # Counts subscribers who joined from (run_date - days) up to run_date,
    # both ends included. Column 4 is joined_on, written like "2026-10-21".
    earliest: date = run_date - timedelta(days=days)
    recent: list[list[str]] = [
        row
        for row in subscriber_rows(text)
        if date.fromisoformat(row[4]) >= earliest and date.fromisoformat(row[4]) <= run_date
    ]
    return len(recent)



def recent_report_for_file(path: str, run_date: date, days: int) -> list[str]:
    try:
        text: str = read_subscribers(path)
    except FileNotFoundError:
        return missing_file_message(path)
    count: int = joined_within_days(text, run_date, days)
    return [
        "Joined in the last " + str(days) + " days (up to " + run_date.isoformat() + "): " + str(count)
    ]



def next_send_date(run_date: date) -> date:
    # First day of next month (December rolls over to January of next year),
    # then step forward one day at a time until we reach a Monday.
    if run_date.month == 12:
        day: date = date(run_date.year + 1, 1, 1)
    else:
        day = date(run_date.year, run_date.month + 1, 1)
    while day.weekday() != 0:  # weekday(): Monday is 0, Sunday is 6
        day = day + timedelta(days=1)
    return day

