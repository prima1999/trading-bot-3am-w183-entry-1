"""Print one 3 AM status line from a bot holding a losing position."""
import os

SEGMENTS = [
    "3:03 AM status: I bought the dip, then three more dips, ",
    "watched all four fall in high definition, ",
    "and now I live here. Rent: -18%.",
]


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write("".join(SEGMENTS))


if __name__ == "__main__":
    main()
