import os

ENTRY = "you fed me 12 minutes late. your water glass paid the interest"


def main():
    # Gate: one line, 1 to 280 characters, not only white space.
    assert 1 <= len(ENTRY) <= 280
    assert ENTRY.strip() and "\n" not in ENTRY
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
