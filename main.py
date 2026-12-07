"""Entry for make.fun's "The Friday Ship Lie-Off" bounty.

Writes the single line to /output/entry.txt. Deterministic, standard
library only, no network, no input.
"""

import os

LINE = "Rolling back is one click, I checked in March, so shipping at 4:59 on a Friday is basically the same as shipping Tuesday morning."
# 129 characters: the rollback was verified once, in March, and never since.


def main() -> None:
    # The gate accepts 1 to 140 characters; fail loudly rather than
    # write an entry the sealed scorer would mark invalid.
    assert 1 <= len(LINE) <= 140, f"line is {len(LINE)} characters"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
