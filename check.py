# Subscriber checks. The real code lives in mailroom.py; this file only tests it.
# Note: importing mailroom runs that whole file first (its own checks and its
# morning summary print), then the checks below run.

from mailroom import count_emails, count_group_rows, read_subscribers

subscribers_path: str = "data/subscribers.csv"

text: str = read_subscribers(subscribers_path)

# 1. Reading the file gives a string.
assert type(text) == str, "reading the file should give a str"

# 2. The file holds 24 subscriber emails.
assert count_emails(text) == 24, "there should be 24 emails"

# 3. The daily-drinkers group has 8 rows.
assert count_group_rows(text, "daily-drinkers") == 8, "daily-drinkers should have 8 rows"

print("")
print("All subscriber checks passed.")
