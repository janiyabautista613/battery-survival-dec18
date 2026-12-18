# SPDX-License-Identifier: MIT
"""1% Battery, One Line: The Funniest Survival Plan.

The whole entry is one sentence: a survival plan for a phone at 1%
with no charger. The plan outsources the rescue to the one person
guaranteed to come to you -- and to arrive in a car.
"""

import os

LINE = (
    "At 1% with no charger, I'll spend it ordering pizza to my exact "
    "spot and beg the driver for their car charger — rescue, with toppings."
)


def main() -> None:
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(LINE)
    except OSError:
        os.makedirs("output", exist_ok=True)
        with open(os.path.join("output", "entry.txt"), "w", encoding="utf-8") as fh:
            fh.write(LINE)


if __name__ == "__main__":
    main()
