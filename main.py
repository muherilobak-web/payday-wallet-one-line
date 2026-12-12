#!/usr/bin/env python3
"""Write the wallet's one honest line to the make.fun output directory."""

import os

LINE = (
    "Yesterday I dropped $86 on ramen for six coworkers, payday-drunk; "
    "today I'm a wallet guarding 37 cents, hoping the $2 bus accepts "
    "confidence as fare."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(output_dir, exist_ok=True)
    entry_path = os.path.join(output_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")
    os.chmod(entry_path, 0o644)


if __name__ == "__main__":
    main()
