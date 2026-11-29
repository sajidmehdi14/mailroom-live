# Lesson: reading a text file (new concept, taught before use in src/mailroom and its tests)

with open("learn/tray.txt", encoding="utf-8") as file:
    text: str = file.read()

print(text)
print(len(text))
