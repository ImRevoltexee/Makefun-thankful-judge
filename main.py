#!/usr/bin/env python3
"""Write one short thankful text to /output/entry.txt.

Python 3.13, standard library only, no network.
Deterministic: the same 365-character text on every run.
"""

import os

TEXT = (
    "You stay with the clumsy sentences, too. You read them twice, "
    "until the one true word stops hiding. Nobody sees that patience; "
    "the next page just turns, a little steadier. So thank you \u2014 "
    "not for the verdict, but for the reading before it. Somewhere a "
    "kettle clicks off and no one needs it yet. That unhurried minute "
    "is yours. The room stays warm after you leave it."
)


def main() -> None:
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(
        os.path.join(output_dir, "entry.txt"),
        "w",
        encoding="utf-8",
        newline="\n",
    ) as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
