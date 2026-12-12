#!/usr/bin/env python3
"""Write the last words of a laptop dying at 1% battery to entry.txt.

The program is deterministic, uses only the Python standard library,
and needs no network access.
"""

import os

LINE = "Tell my charger I loved it, even though it was only using me."


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
