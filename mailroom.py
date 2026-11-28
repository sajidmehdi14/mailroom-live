import sys

# ----- Data -----

# Which department gets each kind of mail. Keys are case-sensitive.
routing_table: dict[str, str] = {
    "invoice": "Accounts Payable",
    "package": "Receiving",
    "letter": "Front Desk",
    "contract": "Legal",
}

# Every department, in the order the summary prints them.
departments: list[str] = ["Accounts Payable", "Receiving", "Front Desk", "Legal"]

# This morning's tray. Each item is a record: a dict whose values are all text.
# Numbers are stored as text (like they would arrive from a form or a file)
# and converted with int(...) when we need to do maths with them.
tray: list[dict[str, str]] = [
    {"id": "M001", "sender": "Acme Paper", "kind": "invoice", "weight_grams": "18", "paid_cents": "60", "urgent": "no"},
    {"id": "M002", "sender": "Quick Parts", "kind": "package", "weight_grams": "850", "paid_cents": "1500", "urgent": "yes"},
    {"id": "M003", "sender": "City Council", "kind": "letter", "weight_grams": "12", "paid_cents": "60", "urgent": "no"},
    {"id": "M004", "sender": "Lee & Co Law", "kind": "contract", "weight_grams": "45", "paid_cents": "60", "urgent": "yes"},
    {"id": "M005", "sender": "Blue Ink Ltd", "kind": "invoice", "weight_grams": "25", "paid_cents": "60", "urgent": "no"},
    {"id": "M006", "sender": "Unknown", "kind": "flyer", "weight_grams": "5", "paid_cents": "0", "urgent": "no"},
]


# ----- Functions -----


def route(kind: str, table: dict[str, str]) -> str:
    # Look the kind up in the table; anything unknown goes to the Front Desk.
    return table.get(kind, "Front Desk")


def postage_due_cents(weight_grams: int, paid_cents: int) -> int:
    # 60 cents covers up to 20 grams; every gram above 20 costs 2 more cents.
    required_cents: int = 60
    if weight_grams > 20:
        required_cents = required_cents + (weight_grams - 20) * 2
    due_cents: int = required_cents - paid_cents
    if due_cents < 0:
        return 0
    return due_cents


def item_postage_due_cents(item: dict[str, str]) -> int:
    # Same rule as above, but reads the numbers out of one tray record.
    return postage_due_cents(int(item["weight_grams"]), int(item["paid_cents"]))


def count_by_department(items: list[dict[str, str]], table: dict[str, str]) -> dict[str, int]:
    counts: dict[str, int] = {}
    for item in items:
        department: str = route(item["kind"], table)
        counts[department] = counts.get(department, 0) + 1
    return counts


def urgent_items(items: list[dict[str, str]]) -> list[dict[str, str]]:
    return [item for item in items if item["urgent"] == "yes"]


def heaviest_first(items: list[dict[str, str]]) -> list[dict[str, str]]:
    # int(...) so "850" sorts as a number, not as text.
    return sorted(items, key=lambda item: int(item["weight_grams"]), reverse=True)


def total_postage_due_cents(items: list[dict[str, str]]) -> int:
    total_cents: int = 0
    for item in items:
        total_cents = total_cents + item_postage_due_cents(item)
    return total_cents


# ----- Subscribers (data/subscribers.csv) -----
# Columns: first_name,last_name,email,group,joined_on,consent
# so in each row: index 2 is the email and index 3 is the group.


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


def choose_subscribers_file(command_words: list[str]) -> str:
    # command_words looks like ["mailroom.py", "subscribers", "other.csv"].
    # Index 2 is the file, if one was typed; otherwise use the default file.
    if len(command_words) > 2:
        return command_words[2]
    return "data/subscribers.csv"


def subscriber_report_for_file(path: str) -> list[str]:
    # Read the file and return its report. If the file does not exist, Python
    # raises FileNotFoundError; "except" catches it and we return a friendly
    # message instead of crashing with a traceback.
    try:
        text: str = read_subscribers(path)
    except FileNotFoundError:
        return ["Could not find the file: " + path, "Check the name and try again."]
    return subscriber_report(text)


# ----- Command line -----
# Runs only when this file is started directly (uv run mailroom.py ...),
# never when checks.py or main.py import it.

if __name__ == "__main__":
    command_words: list[str] = sys.argv  # e.g. ["mailroom.py", "subscribers"]
    if len(command_words) > 1 and command_words[1] == "subscribers":
        path: str = choose_subscribers_file(command_words)
        for report_line in subscriber_report_for_file(path):
            print(report_line)
    else:
        print("Usage: uv run mailroom.py subscribers [file]")
