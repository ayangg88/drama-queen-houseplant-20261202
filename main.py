"""Drama Queen Houseplant — make.fun entry.

Writes one line, in the voice of a houseplant nobody has watered, to
/output/entry.txt. The line is a single dramatic, funny complaint about
the neglect: moved for better light, then left to die in it.
"""

import os

LINE = (
    "You moved me for better light and then left me here to die in it. "
    "This is not neglect. This is a sunlit crime scene."
)


def main() -> str:
    text = LINE.strip()
    assert 1 <= len(text) <= 140, f"entry must be 1-140 chars, got {len(text)}"
    assert text == text.strip() and "\n" not in text
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text + "\n")
    print(text)
    return text


if __name__ == "__main__":
    main()
