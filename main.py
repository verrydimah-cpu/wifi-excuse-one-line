"""One funny line: the excuse the Wi-Fi gave for dropping the connection."""

import os

LINE = (
    "I didn't drop you; my red light was blinking 'send help' while "
    "your neighbour microwaved fish on my frequency and 38 devices "
    "demanded 4K at once."
)


def main() -> None:
    assert 1 <= len(LINE) <= 200
    try:
        os.makedirs("/output", exist_ok=True)
        out = "/output/entry.txt"
    except OSError:
        os.makedirs("output", exist_ok=True)
        out = "output/entry.txt"
    with open(out, "w", encoding="utf-8") as f:
        f.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
