#!/usr/bin/env python3
"""One Line to Your Past Self Before That Trade.

Writes exactly one line to /output/entry.txt: the warning the entrant
wishes they could send back to themself at 2 a.m., three minutes before
the dev of MOONCAT dumps on an $800 ape.

Deterministic: same bytes on every run, stdlib only, no network, no
environment input.
"""

LINE = (
    "Don't ape $800 into MOONCAT at 2 a.m. \u2014 the dev sells at 2:03, "
    "your rent is due on the 1st, and he knows it."
)


def main() -> None:
    import os

    # Gate self-check: one line, 1-280 chars, not only whitespace.
    assert 1 <= len(LINE) <= 280, "entry out of gate range"
    assert "\n" not in LINE and LINE.strip(), "entry must be a single line"

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
