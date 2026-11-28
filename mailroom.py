def route(kind: str) -> str:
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


print(route("invoice"))
print(route("Package"))
print(postage_due_cents(15, 60))
print(postage_due_cents(50, 60))
print(postage_due_cents(10, 100))

assert route("letter") == "Front Desk", "letters go to the front desk"
