"""The Alarm Clock's Funniest Excuse.

Writes one line, spoken by the alarm clock itself, to the output file.

Contract (program/v1): exactly one line, 1-100 characters, plain UTF-8
text, written to $MAKEFUN_OUTPUT_DIR/entry.txt (default /output).
"""

import os

EXCUSE = (
    "Dave, I rang at 7, you snoozed me four times, so I quit: "
    "your 9 a.m. meeting can wake itself up."
)


def target_path() -> str:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    return os.path.join(out_dir, "entry.txt")


def main() -> None:
    line = EXCUSE.strip()
    if not 1 <= len(line) <= 100:
        raise ValueError(f"entry must be 1-100 chars, got {len(line)}")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if " " not in line:
        raise ValueError("entry must be a sentence, not a single word")
    path = target_path()
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(line + "\n")


if __name__ == "__main__":
    main()
