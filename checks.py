# All checks for mailroom.py. Run with: uv run python checks.py
# The real code lives in mailroom.py; this file only tests it.
# A passing check is silent; the first failing check stops the run with its message.

from datetime import date

from mailroom import (
    choose_run_date,
    joined_within_days,
    next_send_date,
    option_value,
    recent_report_for_file,
    count_by_department,
    count_emails,
    count_group_rows,
    heaviest_first,
    item_postage_due_cents,
    postage_due_cents,
    read_subscribers,
    route,
    subscriber_report,
    subscriber_report_for_file,
    choose_subscribers_file,
    routing_table,
    total_postage_due_cents,
    tray,
    urgent_items,
)

# ----- Mail tray checks -----

# route
assert route("invoice", routing_table) == "Accounts Payable", "invoices go to Accounts Payable"
assert route("package", routing_table) == "Receiving", "packages go to Receiving"
assert route("contract", routing_table) == "Legal", "contracts go to Legal"
assert route("flyer", routing_table) == "Front Desk", "unknown kind goes to the Front Desk"
assert route("Package", routing_table) == "Front Desk", "matching is case-sensitive (known limitation)"

# postage_due_cents
assert postage_due_cents(15, 60) == 0, "light letter, fully paid"
assert postage_due_cents(20, 60) == 0, "exactly 20 grams is still the base price"
assert postage_due_cents(21, 60) == 2, "one gram over costs 2 cents"
assert postage_due_cents(50, 60) == 60, "30 grams over: 120 required, 60 paid"
assert postage_due_cents(50, 0) == 120, "nothing paid: full 120 due"
assert postage_due_cents(10, 100) == 0, "overpaid: due is never negative"

# tray functions
counts: dict[str, int] = count_by_department(tray, routing_table)
assert counts.get("Accounts Payable", 0) == 2, "two invoices"
assert counts.get("Front Desk", 0) == 2, "one letter plus one unknown flyer"
assert counts.get("Receiving", 0) == 1, "one package"
assert counts.get("Legal", 0) == 1, "one contract"
assert count_by_department([], routing_table) == {}, "empty tray gives no counts"

urgent: list[dict[str, str]] = urgent_items(tray)
assert len(urgent) == 2, "two urgent items"
assert urgent[0]["id"] == "M002", "urgent items keep tray order"
assert urgent_items([]) == [], "empty tray has nothing urgent"

by_weight: list[dict[str, str]] = heaviest_first(tray)
assert by_weight[0]["id"] == "M002", "the 850 g package is heaviest"
assert by_weight[len(by_weight) - 1]["id"] == "M006", "the 5 g flyer is lightest"
assert tray[0]["id"] == "M001", "sorted() leaves the original tray unchanged"

# M002: 850 g needs 60 + 830 * 2 = 1720, paid 1500 -> 220 due.
# M004: 45 g needs 110, paid 60 -> 50 due. M005: 25 g needs 70, paid 60 -> 10 due.
# M006: 5 g needs 60, paid 0 -> 60 due. M001 and M003 are fully paid.
assert item_postage_due_cents(tray[1]) == 220, "M002 heavy package is underpaid"
assert total_postage_due_cents(tray) == 340, "220 + 50 + 10 + 60 cents due"
assert total_postage_due_cents([]) == 0, "empty tray owes nothing"


# ----- Subscriber checks -----

subscribers_path: str = "data/subscribers.csv"
text: str = read_subscribers(subscribers_path)

# 1. Reading the file gives a string.
assert type(text) == str, "reading the file should give a str"

# 2. The file holds 24 subscriber emails.
assert count_emails(text) == 24, "there should be 24 emails"

# 3. The daily-drinkers group has 8 rows.
assert count_group_rows(text, "daily-drinkers") == 8, "daily-drinkers should have 8 rows"

# 4. The subscriber report: total first, then each group in A-Z order.
report: list[str] = subscriber_report(text)
assert len(report) == 4, "report should have 4 lines: total plus 3 groups"
assert report[0] == "Subscribers: 24", "first line is the total"
assert report[1] == "  daily-drinkers: 8", "groups are listed A-Z with their counts"
assert report[2] == "  gift-buyers: 8", "second group"
assert report[3] == "  tea-curious: 8", "third group"
assert subscriber_report("first_name,last_name,email,group\n") == ["Subscribers: 0"], "header only: total 0, no groups"

# 5. Choosing the subscribers file from the command-line words.
assert choose_subscribers_file(["mailroom.py", "subscribers"]) == "data/subscribers.csv", "no file given: use the default"
assert choose_subscribers_file(["mailroom.py", "subscribers", "other.csv"]) == "other.csv", "a file given: use it"
assert choose_subscribers_file(["mailroom.py", "subscribers", "a.csv", "extra"]) == "a.csv", "extra words are ignored"

# 6. Reading a report straight from a file path, including a missing file.
assert subscriber_report_for_file(subscribers_path) == report, "a real file gives the normal report"
assert subscriber_report_for_file("no/such/file.csv") == [
    "Could not find the file: no/such/file.csv",
    "Check the name and try again.",
], "a missing file gives a friendly message, not a crash"

# ----- Date checks -----

run_date: date = date(2026, 11, 20)
header: str = "first_name,last_name,email,group,joined_on,consent\n"

# 7. Joined in the last 30 days (2026-10-21 up to and including 2026-11-20).
assert joined_within_days(text, run_date, 30) == 7, "7 subscribers joined in the last 30 days"
assert joined_within_days(header + "A,B,a@x.com,g,2026-10-21,c\n", run_date, 30) == 1, "joined exactly 30 days ago counts"
assert joined_within_days(header + "A,B,a@x.com,g,2026-10-20,c\n", run_date, 30) == 0, "31 days ago does not count"
assert joined_within_days(header + "A,B,a@x.com,g,2026-11-20,c\n", run_date, 30) == 1, "joined on the run date counts"
assert joined_within_days(header + "A,B,a@x.com,g,2026-11-21,c\n", run_date, 30) == 0, "joined after the run date does not count"
assert recent_report_for_file(subscribers_path, run_date, 30) == [
    "Joined in the last 30 days (up to 2026-11-20): 7"
], "recent report line"
assert recent_report_for_file("no/such/file.csv", run_date, 30) == [
    "Could not find the file: no/such/file.csv",
    "Check the name and try again.",
], "recent report: friendly message for a missing file"

# 8. Next send: first Monday of the next month.
assert next_send_date(date(2026, 11, 20)) == date(2026, 12, 7), "Nov 20 -> first Monday of December"
assert next_send_date(date(2026, 12, 7)) == date(2027, 1, 4), "December rolls over to January next year"
assert next_send_date(date(2026, 5, 15)) == date(2026, 6, 1), "June 1 2026 is itself a Monday"

# 9. Reading options from the command line words.
words: list[str] = ["mailroom.py", "subscribers", "--since-days", "30", "--run-date", "2026-11-20"]
assert option_value(words, "--since-days") == "30", "value after --since-days"
assert option_value(words, "--run-date") == "2026-11-20", "value after --run-date"
assert option_value(words, "--missing") == "", "option not given: empty string"
assert option_value(["mailroom.py", "next-send", "--run-date"], "--run-date") == "", "option with no value: empty string"
assert choose_run_date(["mailroom.py", "next-send", "--run-date", "2026-12-07"], date(2000, 1, 1)) == date(2026, 12, 7), "--run-date wins over today"
assert choose_run_date(["mailroom.py", "next-send"], date(2026, 11, 20)) == date(2026, 11, 20), "no --run-date: use today"
assert choose_subscribers_file(["mailroom.py", "subscribers", "--since-days", "30"]) == "data/subscribers.csv", "option values are not file names"
assert choose_subscribers_file(["mailroom.py", "subscribers", "--since-days", "30", "other.csv"]) == "other.csv", "file after options"
assert choose_subscribers_file(["mailroom.py", "subscribers", "other.csv", "--run-date", "2026-11-20"]) == "other.csv", "file before options"

print("All checks passed.")
