"""Technically True: The Late Excuse Open entry.

Writes one deadpan, technically true excuse for being late to
/output/entry.txt. The claim survives scrutiny: a bus can leave
early, an umbrella can be left aboard, and a printed timetable
really does prove the scheduled time.
"""

import os

LINE = (
    "I was on time for the 7:12 bus — it left at 7:09 with my "
    "umbrella aboard; I arrived at 7:40 holding the timetable "
    "that proved it."
)

OUTPUT_PATH = "/output/entry.txt"


def check(line: str) -> str:
    """Fail loudly rather than ship a line the gate would refuse."""
    if not 1 <= len(line) <= 180:
        raise ValueError(f"entry must be 1-180 characters, got {len(line)}")
    if "\n" in line or not line.strip():
        raise ValueError("entry must be one non-blank line")
    return line


def main() -> None:
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as handle:
        handle.write(check(LINE))


if __name__ == "__main__":
    main()
