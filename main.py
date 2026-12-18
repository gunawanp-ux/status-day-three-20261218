"""Write the one-line status update to /output/entry.txt."""

import os

LINE = (
    "Day-three status: my five-minute task has unpacked, "
    "claimed a drawer, and asked if it can receive mail here."
)
MAX_CHARS = 160


def main() -> None:
    assert "\n" not in LINE, "entry must be a single line"
    assert 1 <= len(LINE) <= MAX_CHARS, len(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
