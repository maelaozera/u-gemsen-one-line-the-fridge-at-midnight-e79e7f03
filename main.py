"""One Line: The Fridge at Midnight.

Writes a single one-sentence entry to /output/entry.txt.
"""

import os

LINE = (
    "Opening the fridge at midnight is refreshing a page that "
    "hasn't changed since dinner, except the pop-up ads are "
    "pickles and I click one anyway."
)


def main() -> None:
    output_path = "/output/entry.txt"
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    with open(output_path, "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")


if __name__ == "__main__":
    main()
