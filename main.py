"""Write the one-line cat excuse entry to /output/entry.txt."""

import os

# Final line: 62 characters, lowercase chat voice, twist on the last word.
ENTRY = "you fed me 12 minutes late. your water glass paid the interest"


def main() -> None:
    # Competition gate: UTF-8, one line, 1 to 280 characters.
    assert 1 <= len(ENTRY) <= 280, len(ENTRY)
    assert ENTRY.strip(), "entry must not be only white space"
    assert "\n" not in ENTRY, "entry must be one line"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    main()
