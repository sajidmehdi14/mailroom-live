# Tests for reading and reporting on data/subscribers.csv.
# Run from the project folder (uv run pytest) so the data path is found.

from mailroom.subscribers import (
    count_emails,
    count_group_rows,
    parse_subscribers,
    read_subscribers,
    subscriber_report,
    subscriber_report_for_file,
)

SUBSCRIBERS_PATH: str = "data/subscribers.csv"


def test_reading_the_file_gives_a_string() -> None:
    assert type(read_subscribers(SUBSCRIBERS_PATH)) == str


def test_file_holds_24_emails() -> None:
    assert count_emails(parse_subscribers(read_subscribers(SUBSCRIBERS_PATH))) == 24


def test_daily_drinkers_group_has_8_rows() -> None:
    assert count_group_rows(parse_subscribers(read_subscribers(SUBSCRIBERS_PATH)), "daily-drinkers") == 8


def test_report_lists_total_then_each_group_a_to_z() -> None:
    assert subscriber_report(parse_subscribers(read_subscribers(SUBSCRIBERS_PATH))) == [
        "Subscribers: 24",
        "  daily-drinkers: 8",
        "  gift-buyers: 8",
        "  tea-curious: 8",
    ]


def test_header_only_file_reports_zero_and_no_groups() -> None:
    assert subscriber_report(parse_subscribers("first_name,last_name,email,group\n")) == ["Subscribers: 0"]


def test_report_for_real_file_matches_report_for_its_text() -> None:
    expected: list[str] = subscriber_report(parse_subscribers(read_subscribers(SUBSCRIBERS_PATH)))
    assert subscriber_report_for_file(SUBSCRIBERS_PATH) == expected


def test_missing_file_gives_friendly_message() -> None:
    assert subscriber_report_for_file("no/such/file.csv") == [
        "Could not find the file: no/such/file.csv",
        "Check the name and try again.",
    ]
