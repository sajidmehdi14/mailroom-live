"""Lesson: classes and dataclasses. Run with: uv run python learn/classes.py

PREDICT first: write down what each print shows, then run the file.
"""

from dataclasses import dataclass


# 1. A dataclass: a record with named, typed fields.
#    @dataclass (a "decorator") writes __init__ for us from the fields below.
@dataclass
class Cup:
    tea: str
    grams: int


cup: Cup = Cup("sencha", 3)  # fields in the order they are written above
print(cup.tea)  # read a field with a dot, not cup["tea"]
print(cup.grams + 1)  # grams is already an int: no int(...) needed
print(cup)  # a dataclass prints itself nicely


# 2. A plain class: we write __init__ ourselves, and add methods.
#    `self` is the object the method was called on.
class Note:
    def __init__(self, text: str) -> None:
        self.text: str = text
        self.words: list[str] = text.split()  # worked out once, when the Note is made

    def with_name(self, name: str) -> Note:
        # .replace(old, new) gives a NEW str; the old one is unchanged.
        return Note(self.text.replace("{{name}}", name))


note: Note = Note("Hello {{name}}, enjoy your tea")
named: Note = note.with_name("Ayesha")
print(named.text)
print(note.text)  # the original note: did it change?
print(len(note.words))
print("Ayesha" in named.text)  # `in` on two strs: is one inside the other?
