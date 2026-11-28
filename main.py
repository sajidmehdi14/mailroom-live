# Prints the morning mailroom summary. Run with: uv run python main.py
# All data and logic live in mailroom.py; this file only shows the results.

from mailroom import (
    count_by_department,
    departments,
    heaviest_first,
    item_postage_due_cents,
    route,
    routing_table,
    total_postage_due_cents,
    tray,
    urgent_items,
)

counts: dict[str, int] = count_by_department(tray, routing_table)
urgent: list[dict[str, str]] = urgent_items(tray)
by_weight: list[dict[str, str]] = heaviest_first(tray)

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
