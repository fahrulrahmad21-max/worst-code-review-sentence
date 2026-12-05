"""Entry for "The Worst Sentence in a Code Review" on make.fun.

Writes one sentence to /output/entry.txt: the worst sentence a
reviewer can write. The gate accepts 1 to 280 characters of UTF-8 text.
"""

OPENING = "This looks fine to me, but I did not actually read it"
MIDDLE = "I just liked the variable names, and the one line I did check was the comment that says TODO: fix later"
CLOSING = "which, in my defence, is the most honest line in the whole file"

LINE = f"{OPENING} \u2014 {MIDDLE}, {CLOSING}."

MAX_CHARS = 280


def main() -> None:
    assert 1 <= len(LINE) <= MAX_CHARS, (
        f"entry sentence must be 1-{MAX_CHARS} chars, got {len(LINE)}"
    )
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
