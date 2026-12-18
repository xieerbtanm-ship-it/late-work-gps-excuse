#!/usr/bin/env python3
"""Write the LateAgain one-liner entry to /output/entry.txt."""

import os

ENTRY_LINE = (
    "LateAgain: tap once for a boss-proof excuse, live traffic proof, "
    "and an ETA your manager actually believes—download now and never "
    "sweat being late again."
)

OUTPUT_DIR = "/output"
OUTPUT_PATH = os.path.join(OUTPUT_DIR, "entry.txt")


def main():
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    # Write to a temp file in the same directory, then replace atomically
    # so a partial entry is never visible if the process is interrupted.
    tmp_path = OUTPUT_PATH + ".tmp"
    with open(tmp_path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(ENTRY_LINE + "\n")
        fh.flush()
        os.fsync(fh.fileno())
    os.chmod(tmp_path, 0o644)
    os.replace(tmp_path, OUTPUT_PATH)


if __name__ == "__main__":
    main()
