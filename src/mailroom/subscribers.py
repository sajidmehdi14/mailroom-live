"""Subscribers and dates: reading data/subscribers.csv, counting and reporting on it."""

from dataclasses import dataclass
from datetime import date, timedelta


@dataclass
class Subscriber:
    # One row of data/subscribers.csv, with joined_on already turned into a date.
    first_name: str
    last_name: str
    email: str
    group: str
    joined_on: date
    consent: str


def read_subscribers(path: str) -> str:
    # Return the whole file as one str. "with" closes the file for us.
    with open(path, encoding="utf-8") as file:
        text: str = file.read()
    return text


def parse_subscribers(text: str) -> list[Subscriber]:
    # Turn the file's text into Subscriber objects, skipping the header and blank lines.
    # Columns: first_name,last_name,email,group,joined_on,consent
    # This is the ONLY place that knows the column order.
    subscribers: list[Subscriber] = []
    for line in text.splitlines()[1:]:  # everything after line 0, the header
        if line != "":
            fields: list[str] = line.split(",")
            subscribers.append(
                Subscriber(fields[0], fields[1], fields[2], fields[3], date.fromisoformat(fields[4]), fields[5])
            )
    return subscribers


def count_emails(subscribers: list[Subscriber]) -> int:
    emails: list[str] = [subscriber.email for subscriber in subscribers if subscriber.email != ""]
    return len(emails)


def count_group_rows(subscribers: list[Subscriber], group: str) -> int:
    in_group: list[Subscriber] = [subscriber for subscriber in subscribers if subscriber.group == group]
    return len(in_group)


def subscriber_groups(subscribers: list[Subscriber]) -> list[str]:
    # Every group name that appears, once each, in A-Z order.
    groups: list[str] = []
    for subscriber in subscribers:
        if subscriber.group not in groups:
            groups.append(subscriber.group)
    return sorted(groups)


def subscriber_report(subscribers: list[Subscriber]) -> list[str]:
    # The total first, then one indented line per group with its count.
    lines: list[str] = ["Subscribers: " + str(count_emails(subscribers))]
    for group in subscriber_groups(subscribers):
        lines.append("  " + group + ": " + str(count_group_rows(subscribers, group)))
    return lines


def subscriber_report_for_file(path: str) -> list[str]:
    # Read the file and return its report. If the file does not exist, Python
    # raises FileNotFoundError; "except" catches it and we return a friendly
    # message instead of crashing with a traceback.
    try:
        text: str = read_subscribers(path)
    except FileNotFoundError:
        return missing_file_message(path)
    return subscriber_report(parse_subscribers(text))



def missing_file_message(path: str) -> list[str]:
    return ["Could not find the file: " + path, "Check the name and try again."]



# ----- Dates -----
# Rule: the logic never reads today's date. The run date is always passed in;
# only mailroom.commands calls date.today().


def joined_within_days(subscribers: list[Subscriber], run_date: date, days: int) -> int:
    # Counts subscribers who joined from (run_date - days) up to run_date, both ends included.
    earliest: date = run_date - timedelta(days=days)
    recent: list[Subscriber] = [
        subscriber for subscriber in subscribers if subscriber.joined_on >= earliest and subscriber.joined_on <= run_date
    ]
    return len(recent)



def recent_report_for_file(path: str, run_date: date, days: int) -> list[str]:
    try:
        text: str = read_subscribers(path)
    except FileNotFoundError:
        return missing_file_message(path)
    count: int = joined_within_days(parse_subscribers(text), run_date, days)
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

