"""Lesson: what is inside an emoji, and how wide it is. Run with: uv run python learn/emoji_width.py

PREDICT first: for each word below, guess len(word) and the list of widths. Then run.
"""

import unicodedata

# A str is a list of "code points" (single characters to Python). A `for` loop
# over a str gives them one at a time. Some emoji are several code points glued
# together:
#   👍🏽  = 👍 + a skin-tone modifier
#   👨‍👩‍👧 = 👨 + joiner + 👩 + joiner + 👧   (the joiner, "‍", is invisible)
words: list[str] = ["A", "🍵", "👍🏽", "👨‍👩‍👧"]

for word in words:
    # east_asian_width says how wide a character is drawn: "W" (wide) or "F" (full)
    # take 2 columns on screen; "Na" (narrow, e.g. letters) and "N" take 1.
    widths: list[str] = [unicodedata.east_asian_width(char) for char in word]
    print(word, len(word), widths)

# "‍" is a way to WRITE a character by its number: here the invisible joiner.
print("‍" in "👨‍👩‍👧")  # is the joiner inside the family emoji?
