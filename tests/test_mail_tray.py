# Tests for routing, postage and the morning mail tray.

from mailroom.tray import (
    count_by_department,
    heaviest_first,
    item_postage_due_cents,
    postage_due_cents,
    route,
    routing_table,
    total_postage_due_cents,
    tray,
    urgent_items,
)

# ----- route -----


def test_invoices_go_to_accounts_payable() -> None:
    assert route("invoice", routing_table) == "Accounts Payable"


def test_packages_go_to_receiving() -> None:
    assert route("package", routing_table) == "Receiving"


def test_contracts_go_to_legal() -> None:
    assert route("contract", routing_table) == "Legal"


def test_unknown_kind_goes_to_front_desk() -> None:
    assert route("flyer", routing_table) == "Front Desk"


def test_route_matching_is_case_sensitive() -> None:
    # Known limitation: "Package" is not "package".
    assert route("Package", routing_table) == "Front Desk"


# ----- postage_due_cents -----
# Rule: 60 cents covers up to 20 grams; every gram above 20 costs 2 more cents.


def test_light_letter_fully_paid_owes_nothing() -> None:
    assert postage_due_cents(15, 60) == 0


def test_exactly_20_grams_is_still_base_price() -> None:
    assert postage_due_cents(20, 60) == 0


def test_one_gram_over_costs_2_cents() -> None:
    assert postage_due_cents(21, 60) == 2


def test_30_grams_over_with_base_paid_owes_60() -> None:
    assert postage_due_cents(50, 60) == 60


def test_nothing_paid_owes_full_price() -> None:
    assert postage_due_cents(50, 0) == 120


def test_overpaid_postage_due_is_never_negative() -> None:
    assert postage_due_cents(10, 100) == 0


# ----- the tray -----


def test_two_invoices_go_to_accounts_payable() -> None:
    assert count_by_department(tray, routing_table).get("Accounts Payable", 0) == 2


def test_letter_and_unknown_flyer_go_to_front_desk() -> None:
    assert count_by_department(tray, routing_table).get("Front Desk", 0) == 2


def test_one_package_goes_to_receiving() -> None:
    assert count_by_department(tray, routing_table).get("Receiving", 0) == 1


def test_one_contract_goes_to_legal() -> None:
    assert count_by_department(tray, routing_table).get("Legal", 0) == 1


def test_empty_tray_gives_no_department_counts() -> None:
    assert count_by_department([], routing_table) == {}


def test_tray_has_two_urgent_items() -> None:
    assert len(urgent_items(tray)) == 2


def test_urgent_items_keep_tray_order() -> None:
    assert urgent_items(tray)[0]["id"] == "M002"


def test_empty_tray_has_nothing_urgent() -> None:
    assert urgent_items([]) == []


def test_heaviest_item_comes_first() -> None:
    assert heaviest_first(tray)[0]["id"] == "M002"


def test_lightest_item_comes_last() -> None:
    by_weight: list[dict[str, str]] = heaviest_first(tray)
    assert by_weight[len(by_weight) - 1]["id"] == "M006"


def test_sorting_leaves_original_tray_unchanged() -> None:
    heaviest_first(tray)
    assert tray[0]["id"] == "M001"


def test_heavy_underpaid_package_owes_220() -> None:
    # M002: 850 g needs 60 + 830 * 2 = 1720, paid 1500 -> 220 due.
    assert item_postage_due_cents(tray[1]) == 220


def test_total_postage_due_for_tray_is_340() -> None:
    # M002 220 + M004 50 + M005 10 + M006 60. M001 and M003 are fully paid.
    assert total_postage_due_cents(tray) == 340


def test_empty_tray_owes_no_postage() -> None:
    assert total_postage_due_cents([]) == 0
