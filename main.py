"""Name a Tiny Holiday for Today — make.fun entry.

Writes one invented tiny holiday (name + one-line celebration,
at most 140 characters) to /output/entry.txt.
"""

import os

ENTRY = (
    "Pocket New Year: today at noon, count down from ten, toast "
    "with your mug, and make one resolution that expires at dinner."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 140, len(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
