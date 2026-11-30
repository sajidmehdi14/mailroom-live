# Tests for reading the command-line words. The words are passed in as lists,
# so no real command line (and no real "today") is needed.

from datetime import date

from mailroom.commands import bad_option_message, choose_run_date, choose_subscribers_file, option_value

WORDS: list[str] = ["mailroom.py", "subscribers", "--since-days", "30", "--run-date", "2026-11-20"]


# ----- option_value -----


def test_option_value_returns_word_after_since_days() -> None:
    assert option_value(WORDS, "--since-days") == "30"


def test_option_value_returns_word_after_run_date() -> None:
    assert option_value(WORDS, "--run-date") == "2026-11-20"


def test_option_not_given_returns_empty_string() -> None:
    assert option_value(WORDS, "--missing") == ""


def test_option_without_value_returns_empty_string() -> None:
    assert option_value(["mailroom.py", "next-send", "--run-date"], "--run-date") == ""


# ----- choose_run_date -----


def test_run_date_option_wins_over_today() -> None:
    words: list[str] = ["mailroom.py", "next-send", "--run-date", "2026-12-07"]
    assert choose_run_date(words, date(2000, 1, 1)) == date(2026, 12, 7)


def test_no_run_date_option_uses_today() -> None:
    assert choose_run_date(["mailroom.py", "next-send"], date(2026, 11, 20)) == date(2026, 11, 20)


# ----- choose_subscribers_file -----


def test_no_file_given_uses_default_file() -> None:
    assert choose_subscribers_file(["mailroom.py", "subscribers"]) == "data/subscribers.csv"


def test_file_given_is_used() -> None:
    assert choose_subscribers_file(["mailroom.py", "subscribers", "other.csv"]) == "other.csv"


def test_extra_words_after_file_are_ignored() -> None:
    assert choose_subscribers_file(["mailroom.py", "subscribers", "a.csv", "extra"]) == "a.csv"


def test_option_values_are_not_taken_as_file_names() -> None:
    words: list[str] = ["mailroom.py", "subscribers", "--since-days", "30"]
    assert choose_subscribers_file(words) == "data/subscribers.csv"


def test_file_after_options_is_found() -> None:
    words: list[str] = ["mailroom.py", "subscribers", "--since-days", "30", "other.csv"]
    assert choose_subscribers_file(words) == "other.csv"


def test_file_before_options_is_found() -> None:
    words: list[str] = ["mailroom.py", "subscribers", "other.csv", "--run-date", "2026-11-20"]
    assert choose_subscribers_file(words) == "other.csv"


# ----- bad_option_message (learner's cases) -----


def test_invalid_run_date_gives_friendly_message() -> None:
    words: list[str] = ["mailroom", "next-send", "--run-date", "2026-13-01"]
    assert bad_option_message(words) == [
        "Not a valid date: 2026-13-01",
        "Use the form YYYY-MM-DD, e.g. 2026-11-20.",
    ]


def test_since_days_that_is_not_a_number_gives_friendly_message() -> None:
    words: list[str] = ["mailroom", "subscribers", "--since-days", "thirty"]
    assert bad_option_message(words) == [
        "Not a whole number of days: thirty",
        "Use a number, e.g. --since-days 30.",
    ]


def test_good_options_give_no_message() -> None:
    assert bad_option_message(WORDS) == []
