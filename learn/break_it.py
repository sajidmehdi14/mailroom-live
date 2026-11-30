"""Milestone 8: break Mailroom on purpose and read the errors.

Run ONE break at a time:   uv run python learn/break_it.py <number>

For each break, PREDICT before you run:
  1. Which error type? (KeyError, IndexError, TypeError, ValueError,
     FileNotFoundError, AttributeError, NameError ...)
  2. Which line of THIS file will the traceback point at?
Write both down, then run and compare.

How to read a traceback (Python prints it when an error is not caught):
  - Start at the BOTTOM line: the error type and its message. That is WHAT went wrong.
  - Read upwards: each "File ..., line N" is one step of the call chain,
    "most recent call last", so the last File line is WHERE it finally broke.
  - The ^^^^ marks point at the exact part of the line that failed.
  - Find the first line that is in YOUR code: that is usually where to fix it.

Pyright can catch some mistakes before anything runs. The lines marked
"# pyright: ignore" hide a pyright error on purpose so this file passes the checks.
After running a break, delete its "# pyright: ignore", run `uv run pyright learn/break_it.py`,
compare its message with the traceback, then put the comment back.
Question to think about: why can pyright never catch breaks 1, 2, 4 and 5?
"""

import sys
from datetime import date

from mailroom.subscribers import Subscriber, joined_within_days, parse_subscribers, read_subscribers
from mailroom.tray import routing_table


def break_1() -> None:
    # Look up a kind of mail the routing table has no entry for, with [] instead of .get().
    department: str = routing_table["postcard"]
    print(department)


def break_2() -> None:
    # A subscriber line with only 3 fields instead of 6.
    text: str = "first_name,last_name,email,group,joined_on,consent\nAyesha,Khan,ayesha@example.com\n"
    subscribers: list[Subscriber] = parse_subscribers(text)
    print(subscribers)


def break_3() -> None:
    # Pass the run date as text instead of a date (you met this one already!).
    subscribers: list[Subscriber] = parse_subscribers(read_subscribers("data/subscribers.csv"))
    print(joined_within_days(subscribers, "2026-11-20", 30))  # pyright: ignore


def break_4() -> None:
    # A joined_on date written the European way.
    text: str = "first_name,last_name,email,group,joined_on,consent\nAyesha,Khan,a@example.com,g,20-11-2026,yes\n"
    print(parse_subscribers(text))


def break_5() -> None:
    # Read a file whose name has a typo.
    print(read_subscribers("data/subscriber.csv"))


def break_6() -> None:
    # Ask a Subscriber for a field it does not have (it is `email`, not `mail`).
    subscriber: Subscriber = Subscriber("Ayesha", "Khan", "a@example.com", "g", date(2026, 11, 20), "yes")
    print(subscriber.mail)  # pyright: ignore


def break_7() -> None:
    # Use a variable before it was ever created (a typo in its name).
    total_emails: int = 24
    print("Expected emails: " + str(total_emails))
    print("Counted emails: " + str(totel_emails))  # pyright: ignore


breaks: dict[str, str] = {
    "1": "routing_table['postcard']",
    "2": "a subscriber line with 3 fields",
    "3": "run date as text",
    "4": "date written 20-11-2026",
    "5": "file name typo",
    "6": "subscriber.mail",
    "7": "variable name typo",
}

if len(sys.argv) < 2 or sys.argv[1] not in breaks:
    print("Usage: uv run python learn/break_it.py <number>")
    for number in breaks:
        print("  " + number + ": " + breaks[number])
elif sys.argv[1] == "1":
    break_1()
elif sys.argv[1] == "2":
    break_2()
elif sys.argv[1] == "3":
    break_3()
elif sys.argv[1] == "4":
    break_4()
elif sys.argv[1] == "5":
    break_5()
elif sys.argv[1] == "6":
    break_6()
else:
    break_7()
