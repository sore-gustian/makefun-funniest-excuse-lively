"""Recalculating.

One line: the funniest excuse for being late to work. The excuse blames
nobody and nothing dramatic; it just extends a little emotional patience
to a GPS that is clearly going through something.
"""

import os

ENTRY = (
    "Sorry I'm late — my GPS kept saying 'recalculating' and I didn't "
    "want to rush it through whatever it's going through."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 160, "the brief caps the excuse at 160 characters"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY + "\n")
    print(ENTRY)


if __name__ == "__main__":
    main()
