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


# ----- Checks -----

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


# ----- Morning summary -----

print("Mailroom summary: " + str(len(tray)) + " items")
print("")
print("By department:")
for department in departments:
    print("  " + department + ": " + str(counts.get(department, 0)))
print("")
print("Urgent:")
for item in urgent:
    print("  " + item["id"] + " from " + item["sender"] + " -> " + route(item["kind"], routing_table))
print("")
print("Postage due:")
for item in tray:
    due_cents: int = item_postage_due_cents(item)
    if due_cents > 0:
        print("  " + item["id"] + " from " + item["sender"] + ": " + str(due_cents) + " cents")
print("  Total: " + str(total_postage_due_cents(tray)) + " cents")
print("")
print("Heaviest item: " + by_weight[0]["id"] + " (" + by_weight[0]["weight_grams"] + " g)")
