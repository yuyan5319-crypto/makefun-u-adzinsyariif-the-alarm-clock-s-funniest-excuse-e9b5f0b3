"""The Alarm Clock's Funniest Excuse.

Spoken by the clock itself: it rang on time, got snoozed four times,
and quits on the spot, leaving the 9 a.m. meeting to wake itself up.
"""

import os

LINE = "Dave, I rang at 7, you snoozed me four times, so I quit: your 9 a.m. meeting can wake itself up."


def main() -> None:
    text = LINE.strip()
    if not 1 <= len(text) <= 100:
        raise ValueError(f"entry must be 1-100 chars, got {len(text)}")
    if "\n" in text:
        raise ValueError("entry must be a single line")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text + "\n")


if __name__ == "__main__":
    main()
