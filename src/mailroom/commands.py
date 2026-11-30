"""The command line: reads the typed words and prints results.

The ONLY module that prints, and the ONLY place that reads today's date.
Run with: uv run mailroom <command> [options]
"""

import sys
from datetime import date

from mailroom.checks import issue_check_report_for_file
from mailroom.subscribers import (
    missing_file_message,
    next_send_date,
    recent_report_for_file,
    subscriber_report_for_file,
)


def plain_words(command_words: list[str]) -> list[str]:
    # The words that are not options: drops every "--name" and the word after it.
    # ["mailroom.py", "subscribers", "--since-days", "30", "a.csv"]
    #   -> ["mailroom.py", "subscribers", "a.csv"]
    plain: list[str] = []
    skip_next: bool = False
    for word in command_words:
        if skip_next:
            skip_next = False
        elif word.startswith("--"):
            skip_next = True
        else:
            plain.append(word)
    return plain



def choose_subscribers_file(command_words: list[str]) -> str:
    # After dropping options, index 2 is the file if one was typed;
    # otherwise use the default file.
    plain: list[str] = plain_words(command_words)
    if len(plain) > 2:
        return plain[2]
    return "data/subscribers.csv"



def option_value(command_words: list[str], name: str) -> str:
    # The word right after `name` (e.g. "--run-date"), or "" if it is missing.
    index: int = 0
    while index < len(command_words) - 1:
        if command_words[index] == name:
            return command_words[index + 1]
        index += 1
    return ""



def choose_run_date(command_words: list[str], today: date) -> date:
    # --run-date wins if it was typed; otherwise use the `today` passed in.
    typed: str = option_value(command_words, "--run-date")
    if typed == "":
        return today
    return date.fromisoformat(typed)



def bad_option_message(command_words: list[str]) -> list[str]:
    # Checks the typed options before anything runs. Returns a friendly message for the
    # first bad one, or [] when they are all fine. date.fromisoformat and int raise
    # ValueError on text they cannot read; "except ValueError" catches just that error.
    typed_date: str = option_value(command_words, "--run-date")
    if typed_date != "":
        try:
            date.fromisoformat(typed_date)
        except ValueError:
            return ["Not a valid date: " + typed_date, "Use the form YYYY-MM-DD, e.g. 2026-11-20."]
    typed_days: str = option_value(command_words, "--since-days")
    if typed_days != "":
        try:
            int(typed_days)
        except ValueError:
            return ["Not a whole number of days: " + typed_days, "Use a number, e.g. --since-days 30."]
    return []



# ----- Command line -----
# Exit codes: 0 means it worked, 1 means something went wrong (a missing file,
# a bad option, or an issue with problems). Scripts and CI read this number.


def print_lines(lines: list[str]) -> None:
    for line in lines:
        print(line)


def run(command_words: list[str], today: date) -> int:
    # Does what the typed words ask, prints the results and RETURNS the exit code.
    # Returning (instead of exiting) lets the tests check the code with a plain assert.
    problems: list[str] = bad_option_message(command_words)
    if problems != []:
        print_lines(problems)
        return 1  # stop here: nothing else runs with a bad option
    run_date: date = choose_run_date(command_words, today)
    command: str = ""
    if len(command_words) > 1:
        command = command_words[1]

    if command == "subscribers":
        path: str = choose_subscribers_file(command_words)
        since_days: str = option_value(command_words, "--since-days")
        if since_days == "":
            report_lines: list[str] = subscriber_report_for_file(path)
        else:
            report_lines = recent_report_for_file(path, run_date, int(since_days))
        print_lines(report_lines)
        if report_lines == missing_file_message(path):
            return 1
        return 0
    if command == "check":
        plain: list[str] = plain_words(command_words)
        if len(plain) <= 2:  # index 2 would be the issue file, e.g. issues/issue-01.md
            print("Which issue? Usage: uv run mailroom check <issue file>")
            return 0
        check_lines: list[str] = issue_check_report_for_file(plain[2])
        print_lines(check_lines)
        if check_lines == ["Subject OK"]:
            return 0
        return 1  # the issue has problems, or the file is missing
    if command == "next-send":
        print("next send: " + next_send_date(run_date).isoformat())
        return 0
    print("Usage:")
    print("  uv run mailroom subscribers [file]")
    print("  uv run mailroom subscribers --since-days N [--run-date YYYY-MM-DD] [file]")
    print("  uv run mailroom next-send [--run-date YYYY-MM-DD]")
    print("  uv run mailroom check <issue file>")
    return 0


def main() -> None:
    # Started by `uv run mailroom ...` (see [project.scripts] in pyproject.toml).
    # The ONLY place in the project that reads today's date.
    # sys.exit hands run()'s exit code to the shell; nothing after it runs.
    sys.exit(run(sys.argv, date.today()))


if __name__ == "__main__":
    main()
