#!/usr/bin/env python3
"""Write Frey's instant-noodles Yelp review to /output/entry.txt."""
from pathlib import Path

ENTRY = (
    "★★☆☆☆ He ran me like the campus copier at 2 a.m.: slides blank "
    "for 8 a.m., seasoning torn with his teeth, boiled blurry, then "
    "filed dinner under 'handled it.'"
)


def main() -> None:
    if not 1 <= len(ENTRY) <= 199 or "\n" in ENTRY:
        raise ValueError("entry must be one line of at most 199 characters")
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(ENTRY, encoding="utf-8", newline="\n")


if __name__ == "__main__":
    main()
