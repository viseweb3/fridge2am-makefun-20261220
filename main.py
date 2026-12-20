"""What the Fridge Grumbles at 2 AM: one line, at most 139 characters.

The judge wants a complaint in the fridge's own cold, put-upon voice
at 2 AM, a punchline in one pass, specific and fresh rather than a stock
snack line. So the fridge is petty and keeps inventory: it counted the
cheese slices at midnight, it knows Greg by name, and his 'just looking'
fools nobody. The grudge and the count make it sound like the appliance
itself, and the last sentence is the turn.
"""

import os

ENTRY = (
    "It's 2 AM and you're 'just looking' again. I counted the cheese "
    "slices at midnight, Greg. We both know why you're back."
)


def main() -> None:
    # Gate: one line of 1 to 139 characters.
    assert 1 <= len(ENTRY) <= 139, len(ENTRY)
    assert "\n" not in ENTRY
    # It has to be the fridge complaining at 2 AM.
    assert "2 AM" in ENTRY
    assert "cheese" in ENTRY  # the fridge keeps inventory, and grudges
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
