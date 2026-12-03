"""Entry program for make.fun news-image-20261203.

The front page for Thursday 3 December 2026 was laid out in design.html
as one HTML page with inline SVG scenes, then rendered once to entry.png
with headless Chrome. This program does the single deterministic thing
the competition asks for: it copies that PNG, byte for byte, to the
output path the grader reads.

There is no network access, no clock and no randomness in here, so two
runs write identical bytes. If entry.png is missing next to this file,
the run fails loudly instead of writing a partial image.
"""

import os
import shutil
import sys


def source_path():
    """Return the path of entry.png sitting beside this file."""
    here = os.path.dirname(os.path.abspath(__file__))
    return os.path.join(here, "entry.png")


def main(argv):
    if len(argv) != 2:
        print("usage: main.py <output-path>", file=sys.stderr)
        return 2
    src = source_path()
    if not os.path.isfile(src):
        print("entry.png not found next to main.py", file=sys.stderr)
        return 1
    out = argv[1]
    parent = os.path.dirname(os.path.abspath(out))
    if parent:
        os.makedirs(parent, exist_ok=True)
    shutil.copyfile(src, out)
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
