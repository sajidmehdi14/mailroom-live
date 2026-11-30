"""Lesson: exit codes. Run with: uv run python learn/exit_codes.py <a number>

Every program hands back a number when it ends: its exit code.
0 means "it worked"; anything else (usually 1) means "something went wrong".
The shell keeps the last exit code in $? so scripts and CI can react to it.

PREDICT first, then run each line and compare:
    uv run python learn/exit_codes.py 5 ; echo "exit code: $?"
    uv run python learn/exit_codes.py -3 ; echo "exit code: $?"
    uv run python learn/exit_codes.py ; echo "exit code: $?"
"""

import sys


def check_number(words: list[str]) -> int:
    # Returns the exit code instead of exiting, so it can be tested with a plain assert.
    if len(words) < 2:
        print("Give me a number.")
        return 1
    if int(words[1]) < 0:
        print("Negative: " + words[1])
        return 1
    print("Fine: " + words[1])
    return 0


# sys.exit(code) ends the program right here and hands `code` to the shell.
# Nothing after this line runs.
sys.exit(check_number(sys.argv))
