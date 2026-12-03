"""One-line laugh-off entry: a single funny line, printed and saved.

The entry text is held in ENTRY below. Running this script prints the
line to stdout and writes the exact same bytes to entry.txt inside
MAKEFUN_OUTPUT_DIR (falling back to an output/ directory next to this
script), so the judge can compare entries by /output/entry.txt.
"""

import os
import sys

ENTRY = "My smart fridge just texted me: 'We're out of food and hope — please stop opening me for comfort.'"

# Gate from the competition rules: 1 to 200 characters, not only whitespace.
if not 1 <= len(ENTRY) <= 200 or not ENTRY.strip():
    raise SystemExit("entry fails the 1-200 character gate")


def output_dir():
    """Resolve where entry.txt goes: the judge's dir, else output/ here."""
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_dir:
        return env_dir
    here = os.path.dirname(os.path.abspath(__file__))
    return os.path.join(here, "output")


def main():
    text = ENTRY
    print(text)
    out_dir = output_dir()
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(text)
    return 0


if __name__ == "__main__":
    sys.exit(main())
