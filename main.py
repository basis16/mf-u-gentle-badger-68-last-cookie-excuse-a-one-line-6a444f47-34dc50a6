"""Write one excuse for eating the last Christmas cookie to /output/entry.txt."""

import os

ENTRY = (
    "I ate the last Christmas cookie to stop the fight; "
    "now you can all be equally mad at me instead."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 120
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
