#!/usr/bin/env python3
"""Funniest One-Line World Prediction for 2030.

Writes one funny yet eerily plausible prediction about everyday
life in 2030 to /output/entry.txt (1-180 characters, UTF-8).
Deterministic, standard library only.
"""

import os

# Revised for punch: "text" is funnier and more mundane than "send",
# "midnight ice cream" compresses the scene, and capitalised
# "Discreet Mode" reads as a real paid product tier -- the eerily
# plausible subscription-enshittification twist is the punchline.
LINE = (
    "In 2030, your fridge will text your dentist a photo of your "
    "midnight ice cream \u2014 unless you pay extra for Discreet Mode."
)


def main() -> None:
    output_dir = "/output"
    try:
        os.makedirs(output_dir, exist_ok=True)
    except OSError:
        # Local run without permission for /output: fall back nearby.
        output_dir = os.path.join(os.getcwd(), "output")
        os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
