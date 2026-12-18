"""One Line: The Funniest Excuse for Being Late to Work.

Writes one line (<=160 chars) to /output/entry.txt.
Python 3.13, standard library only.
"""

# The joke: the snooze button holds its own meeting about punctuality,
# and the meeting itself is what runs long.
LINE = (
    "Sorry, my snooze button scheduled a quick meeting "
    "about punctuality and, ironically, it ran long."
)


def main() -> None:
    import os

    text = LINE.strip()
    assert 1 <= len(text) <= 160
    assert "\n" not in text
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
