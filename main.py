"""Write one calm 3 A.M. outage status line to entry.txt."""

import os
from pathlib import Path

MAX_CHARS, OUTPUT_NAME = 140, "entry.txt"

OPENING = ("Primary database", "is face-down")
MIDDLE = ("replicas hold the door", "and writes return")
TIMING = "before your coffee cools"
REASSURANCE = "your data is safe, just briefly shy"


def build_line() -> str:
    """Assemble the status line from its operational fragments."""
    opening = " ".join(OPENING)
    head = f"{opening}, {MIDDLE[0]}, {MIDDLE[1]} {TIMING}"
    return f"{head} — {REASSURANCE}."


def validate(line: str) -> str:
    """Return the line unchanged if it fits the competition rules."""
    assert line, "status line must not be empty"
    assert "\n" not in line and "\r" not in line, "must be a single line"
    assert len(line) <= MAX_CHARS, f"line is {len(line)} chars, max {MAX_CHARS}"
    assert line.endswith(".") and line.count(".") == 1, "must be one sentence"
    return line


def output_path() -> Path:
    """Resolve the entry.txt path from the environment."""
    directory = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    directory.mkdir(parents=True, exist_ok=True)
    return directory / OUTPUT_NAME


def main() -> None:
    line = validate(build_line())
    path = output_path()
    path.write_text(line + "\n", encoding="utf-8")
    print(f"Wrote {len(line)} chars to {path}")


if __name__ == "__main__":
    main()
