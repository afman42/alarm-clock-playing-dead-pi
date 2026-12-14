import os

ENTRY_TEXT = "I screamed at 7:00, you punched snooze nine times and threw me at the wall — forgive me for taking the hint and playing dead."


def validate(text):
    if not 1 <= len(text) <= 200:
        raise ValueError("Entry must contain 1 to 200 characters")
    if text.splitlines() != [text]:
        raise ValueError("Entry must be a single line")
    if text != text.strip():
        raise ValueError("Entry must not have leading or trailing whitespace")
    if not text.endswith("."):
        raise ValueError("Entry must end with a period")


def main():
    validate(ENTRY_TEXT)
    assert 1 <= len(ENTRY_TEXT) <= 200
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as entry:
        entry.write(ENTRY_TEXT)


if __name__ == "__main__":
    main()
