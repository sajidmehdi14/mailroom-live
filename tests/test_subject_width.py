# Tests for how the Subject is counted: by SCREEN WIDTH (the learner's decision).
# A letter or space is 1; an emoji is 2, however many code points it is made of.
# The cases and their answers were decided by the learner.
# Never change an expected answer to make a test pass.

from mailroom.checks import check_subject, subject_width
from mailroom.issue import parse_issue


def test_a_letter_is_1_wide() -> None:
    assert subject_width("A") == 1


def test_tea_emoji_is_2_wide() -> None:
    assert subject_width("🍵") == 2


def test_thumbs_up_with_skin_tone_is_2_wide() -> None:
    assert subject_width("👍🏽") == 2


def test_family_emoji_is_2_wide() -> None:
    assert subject_width("👨‍👩‍👧") == 2


def test_tea_time_with_emoji_is_11_wide() -> None:
    assert subject_width("Tea time 🍵") == 11


def test_ten_tea_emoji_are_20_wide_and_ten_letters_are_10() -> None:
    assert subject_width("🍵" * 10) == 20
    assert subject_width("A" * 10) == 10


# ----- the 50 limit now counts width -----


def test_subject_of_25_tea_emoji_is_exactly_50_wide_and_fine() -> None:
    assert check_subject(parse_issue("Subject: " + "🍵" * 25 + "\n\nHi\n")) == []


def test_subject_of_26_tea_emoji_is_52_wide_and_too_long() -> None:
    problems: list[str] = check_subject(parse_issue("Subject: " + "🍵" * 26 + "\n\nHi\n"))
    assert len(problems) == 1
    assert "too long" in problems[0]
