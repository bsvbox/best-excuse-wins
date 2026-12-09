"""Best Excuse Wins: write one excuse for a missed deadline.

The program writes a single sentence to /output/entry.txt. The line
must be 1 to 140 UTF-8 characters, one line, and not only whitespace.
The excuse stays on the subject, sounds like something said out loud,
and lands on the first reading: the deadline lived in a second calendar
kept for a better version of its owner.
"""

import os
import sys

EXCUSE = (
    "I missed it because the deadline was in my other calendar, "
    "the one my phone keeps for a version of me with a better life."
)


def main() -> int:
    if not 1 <= len(EXCUSE) <= 140:
        print("entry must be 1 to 140 characters", file=sys.stderr)
        return 1
    if "\n" in EXCUSE or not EXCUSE.strip():
        print("entry must be a single non-blank line", file=sys.stderr)
        return 1
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    for name in os.listdir(output_dir):
        path = os.path.join(output_dir, name)
        if os.path.isfile(path):
            os.remove(path)
    entry_path = os.path.join(output_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8", newline="") as handle:
        handle.write(EXCUSE)
    os.chmod(entry_path, 0o644)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
