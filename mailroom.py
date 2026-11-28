def route(kind: str) -> str:
    # Which department gets this kind of mail. Matching is case-sensitive.
    if kind == "invoice":
        return "Accounts Payable"
    elif kind == "package":
        return "Receiving"
    else:
        return "Front Desk"


def postage_due_cents(weight_grams: int, paid_cents: int) -> int:
    # 60 cents covers up to 20 grams; every gram above 20 costs 2 more cents.
    required_cents: int = 60
    if weight_grams > 20:
        required_cents = required_cents + (weight_grams - 20) * 2
    due_cents: int = required_cents - paid_cents
    if due_cents < 0:
        return 0
    return due_cents


# Checks for route
assert route("invoice") == "Accounts Payable", "invoices go to Accounts Payable"
assert route("package") == "Receiving", "packages go to Receiving"
assert route("letter") == "Front Desk", "letters go to the Front Desk"
assert route("") == "Front Desk", "unknown or empty kind goes to the Front Desk"
assert route("Package") == "Front Desk", "matching is case-sensitive (known limitation)"

# Checks for postage_due_cents
assert postage_due_cents(15, 60) == 0, "light letter, fully paid"
assert postage_due_cents(20, 60) == 0, "exactly 20 grams is still the base price"
assert postage_due_cents(21, 60) == 2, "one gram over costs 2 cents"
assert postage_due_cents(50, 60) == 60, "30 grams over: 120 required, 60 paid"
assert postage_due_cents(50, 0) == 120, "nothing paid: full 120 due"
assert postage_due_cents(10, 100) == 0, "overpaid: due is never negative"

print("All mailroom checks passed.")
