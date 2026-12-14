"""The Honest Excuse — make.fun bounty u-jackxyz72-the-honest-excuse-edcdb268.

Writes one line to /output/entry.txt: the excuse given to a boss for
missing a deadline. Deterministic: the same line every run.
"""

import os

EXCUSE = (
    "I didn't miss the deadline because I was busy. I missed it because "
    "I opened the file six times, read the first line, and closed it again "
    "like that counted as working."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(EXCUSE + "\n")


if __name__ == "__main__":
    main()
