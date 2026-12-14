#!/usr/bin/env python3
"""Write one oversleeping excuse to the output directory."""

import os

LINE = (
    "Sorry I'm late: the rooster next door retired, and his replacement "
    "is a pigeon who only coos in lowercase."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(LINE)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
