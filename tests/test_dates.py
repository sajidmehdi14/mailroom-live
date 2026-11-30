# Tests for date logic. Every date is fixed here; nothing reads today's date.

from datetime import date

from mailroom.subscribers import (
    Subscriber,
    joined_within_days,
    next_send_date,
    parse_subscribers,
    read_subscribers,
    recent_report_for_file,
)

SUBSCRIBERS_PATH: str = "data/subscribers.csv"
RUN_DATE: date = date(2026, 11, 20)
HEADER: str = "first_name,last_name,email,group,joined_on,consent\n"


def one_subscriber_joined_on(joined_on: str) -> list[Subscriber]:
    # A tiny file with a header and one subscriber who joined on `joined_on`.
    return parse_subscribers(HEADER + "A,B,a@x.com,g," + joined_on + ",c\n")


# ----- joined in the last N days -----


def test_7_subscribers_joined_in_last_30_days() -> None:
    assert joined_within_days(parse_subscribers(read_subscribers(SUBSCRIBERS_PATH)), RUN_DATE, 30) == 7


def test_run_date_typed_as_text_works_once_turned_into_a_date() -> None:
    # A run date typed as text ("2026-11-20") must be turned into a date first:
    # passing the text itself is a TypeError (str - timedelta).
    run_date: date = date.fromisoformat("2026-11-20")
    assert joined_within_days(parse_subscribers(read_subscribers(SUBSCRIBERS_PATH)), run_date, 30) == 7


def test_joined_exactly_30_days_ago_counts() -> None:
    assert joined_within_days(one_subscriber_joined_on("2026-10-21"), RUN_DATE, 30) == 1


def test_joined_31_days_ago_does_not_count() -> None:
    assert joined_within_days(one_subscriber_joined_on("2026-10-20"), RUN_DATE, 30) == 0


def test_joined_on_run_date_counts() -> None:
    assert joined_within_days(one_subscriber_joined_on("2026-11-20"), RUN_DATE, 30) == 1


def test_joined_after_run_date_does_not_count() -> None:
    assert joined_within_days(one_subscriber_joined_on("2026-11-21"), RUN_DATE, 30) == 0


def test_recent_report_shows_days_run_date_and_count() -> None:
    assert recent_report_for_file(SUBSCRIBERS_PATH, RUN_DATE, 30) == [
        "Joined in the last 30 days (up to 2026-11-20): 7"
    ]


def test_recent_report_missing_file_gives_friendly_message() -> None:
    assert recent_report_for_file("no/such/file.csv", RUN_DATE, 30) == [
        "Could not find the file: no/such/file.csv",
        "Check the name and try again.",
    ]


# ----- next send: first Monday of next month -----


def test_next_send_is_first_monday_of_next_month() -> None:
    assert next_send_date(date(2026, 11, 20)) == date(2026, 12, 7)


def test_next_send_from_december_rolls_over_to_january() -> None:
    assert next_send_date(date(2026, 12, 7)) == date(2027, 1, 4)


def test_next_send_can_be_the_first_of_the_month() -> None:
    # June 1 2026 is itself a Monday.
    assert next_send_date(date(2026, 5, 15)) == date(2026, 6, 1)
