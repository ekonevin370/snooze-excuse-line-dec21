"""Write a one-line snooze excuse to /output/entry.txt."""

import os

ENTRY = (
    "Lend me five more minutes and I'll pay you back by going to bed early "
    "tonight — yes, I'm lying, but at least I'm lying with confidence."
)

assert 1 <= len(ENTRY) <= 200, "entry must be 1-200 characters"


def main() -> None:
    output_path = "/output/entry.txt"
    try:
        os.makedirs(os.path.dirname(output_path), exist_ok=True)
        with open(output_path, "w", encoding="utf-8") as f:
            f.write(ENTRY + "\n")
    except OSError:
        with open("entry.txt", "w", encoding="utf-8") as f:
            f.write(ENTRY + "\n")
    print(ENTRY)


if __name__ == "__main__":
    main()
