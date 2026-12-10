"""Write the one-line commit message entry to /output/entry.txt."""

import os

ENTRY = (
    "refactor: replaced 312 magic numbers with named constants; "
    "SEVEN is 8, TIMEOUT_MS is 'soon', MAX_RETRIES is -1, "
    "and the codebase finally agrees with itself."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 160
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
