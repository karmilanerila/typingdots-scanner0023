import os

# One line, at most 140 characters, per the official brief.

ENTRY = "At 12:17 I made tea for two and set out the good mugs; three dots RSVP'd no."


def main():
    assert 1 <= len(ENTRY) <= 140, len(ENTRY)
    assert "\n" not in ENTRY
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
