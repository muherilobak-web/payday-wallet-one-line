#!/usr/bin/env python3
"""Write the wallet's one honest line to the make.fun output directory."""

import os

LINE = (
    "Yesterday I dropped $86 on ramen for six coworkers, payday-drunk; "
    "today I'm a wallet guarding 37 cents, hoping the $2 bus accepts "
    "confidence as fare."
)


def main() -> None:
    output_dir = (os.environ.get("MAKEFUN_OUTPUT_DIR") or "").strip() or "/output"
    os.makedirs(output_dir, exist_ok=True)
    entry_path = os.path.join(output_dir, "entry.txt")
    # Write beside the target and rename into place, so an interrupted run
    # can never leave a truncated entry.txt behind for the grader to read.
    temp_path = f"{entry_path}.tmp.{os.getpid()}"
    try:
        with open(temp_path, "w", encoding="utf-8") as handle:
            handle.write(LINE + "\n")
            handle.flush()
            os.fsync(handle.fileno())
        os.chmod(temp_path, 0o644)
        os.replace(temp_path, entry_path)
    except BaseException:
        try:
            os.unlink(temp_path)
        except OSError:
            pass
        raise
    os.chmod(entry_path, 0o644)


if __name__ == "__main__":
    main()
