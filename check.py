# Subscribers: tests first, code second.
#
# The three functions below are STUBS: they have the right signature (the
# contract) but do not do the real work yet. The checks at the bottom describe
# the behaviour we want. Running this file now should FAIL. Once file reading
# has been taught, we replace the stubs with real code until every check passes.

subscribers_path: str = "data/subscribers.csv"


# ----- Functions (stubs for now) -----


def read_subscribers(path: str) -> str:
    # Will return the whole file as one piece of text.
    return ""


def count_emails(text: str) -> int:
    # Will return how many subscriber emails the text holds (header not counted).
    return 0


def count_group_rows(text: str, group: str) -> int:
    # Will return how many subscriber rows belong to the given group.
    return 0


# ----- Checks -----

text: str = read_subscribers(subscribers_path)

# 1. Reading the file gives a string.
assert type(text) == str, "reading the file should give a str"

# 2. The file holds 24 subscriber emails.
assert count_emails(text) == 24, "there should be 24 emails"

# 3. The daily-drinkers group has 8 rows.
assert count_group_rows(text, "daily-drinkers") == 8, "daily-drinkers should have 8 rows"

print("All subscriber checks passed.")
