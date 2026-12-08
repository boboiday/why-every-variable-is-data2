#!/usr/bin/env python3
"""One-line entry: why every variable is now data2."""

import os

LINE = (
    "There are only two hard problems in computer science, so I renamed "
    "every variable to data2 and halved my workload."
)


def main() -> None:
    assert 1 <= len(LINE) <= 200 and "\n" not in LINE, "one line, within the gate"
    print(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
