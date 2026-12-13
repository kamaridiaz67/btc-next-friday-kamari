#!/usr/bin/env python3
"""Bitcoin Next Friday: One Number, One Reason.

Writes a single Bitcoin price call to /output/entry.txt.
"""

import os

LINE = (
    "Bitcoin closes next Friday at $49,350: the $46,694 flush held, and "
    "every higher low since Dec 10 says short-covering, not spot selling, "
    "is driving this."
)


def main() -> None:
    # Self-check before writing (revision: verify the one-line gate locally
    # so a failed check never reaches submission).
    assert LINE.strip(), "line must not be only whitespace"
    assert 1 <= len(LINE) <= 199, f"line must be 1-199 chars, got {len(LINE)}"
    assert "\n" not in LINE, "one line only"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
