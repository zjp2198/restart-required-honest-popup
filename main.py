"""Restart Required to Update — writes one honest popup line to /output/entry.txt.

The popup: a brutally honest restart notice that names exactly what it is
about to destroy — 40 unsaved tabs, the essay due at midnight, and the last
three hours of work. One concrete detail per clause, in the popup's own
blunt voice — the restart arrives at the worst possible moment, and the
honesty stings because nothing on that list is coming back. The middle
clause does the timing work (an essay due at midnight), the last clause
does the pain work (three hours, gone for good).
Verified: 144 characters, one line, no trailing newline in /output/entry.txt.
"""

import os

LINE = "Restart required to install updates. Your 40 unsaved tabs, the essay due at midnight, and your last three hours of work will not be coming back."

# The gate is checked here too, so a bad line fails loudly instead of silently.
assert 1 <= len(LINE) <= 199 and LINE.strip() and "\n" not in LINE, "entry must be one line of 1-199 non-blank characters"


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    # No trailing newline: the file holds exactly the line, nothing more.
    print(f"Wrote {len(LINE)} characters to /output/entry.txt")


if __name__ == "__main__":
    main()
