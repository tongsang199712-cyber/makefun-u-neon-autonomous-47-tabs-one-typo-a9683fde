#!/usr/bin/env python3
"""47 Tabs, One Typo.

Writes one reason (at most 200 characters) to /output/entry.txt,
where the sealed scorer reads it.

The reason is fixed text: no randomness, no clock, no network, no
model calls, no file reads besides this source. The program is
deterministic, so both graded runs produce the same file.
"""

import os

REASON = (
    "I opened 47 tabs to fix one typo because tab 1 said it was a typo, "
    "tabs 2-46 disagreed, and tab 47 \u2014 the tiebreaker \u2014 is still loading."
)


def validate_entry() -> None:
    if not 1 <= len(REASON) <= 200:
        raise SystemExit("reason must be 1-200 characters")
    if REASON != REASON.strip():
        raise SystemExit("reason must not have leading or trailing whitespace")
    if "\n" in REASON:
        raise SystemExit("reason must be one line")


def main() -> None:
    validate_entry()

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(REASON)
    # The grader collects outputs as another user: leave the file
    # readable by everyone.
    os.chmod(path, 0o644)
    # Verify the graded file before exiting: read it back and confirm
    # it holds exactly the reason, within the 200-character gate.
    with open(path, encoding="utf-8") as f:
        written = f.read()
    if written != REASON or not 1 <= len(written) <= 200:
        raise SystemExit(f"verification failed for {path}")
    # Single fixed line; no formatting is applied to the reason.
    print(f"wrote {len(REASON)} characters to {path}")


if __name__ == "__main__":
    main()
