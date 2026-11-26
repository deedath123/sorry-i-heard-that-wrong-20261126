"""Entry for make.fun 'Sorry, I Heard That Wrong'.

Writes the one-line smart-speaker apology to /output/entry.txt.
Stdlib only, no network.
"""

import os

ENTRY = "Sorry \u2014 I heard 'call Mom' as 'cancel Mom,' so I blocked her number, ordered 12 pizzas, and told your boss you quit at 3 a.m."


def main() -> None:
    # Gate: 1-140 chars, not only whitespace, exactly one line.
    assert 1 <= len(ENTRY) <= 140, f"entry length {len(ENTRY)} out of range"
    assert ENTRY.strip(), "entry must not be only whitespace"
    assert "\n" not in ENTRY, "entry must be a single line"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
