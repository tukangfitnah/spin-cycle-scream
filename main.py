"""Write the entry line to entry.txt inside the output directory.

One line, 126 characters: the funniest thing a washing machine would say,
in first person, for make.fun's "The Funniest Thing Your Washing Machine
Would Say" bounty. Python 3.13 standard library only: no network, no clock,
no randomness, no third-party packages. Two runs write byte-identical
output (the line plus one trailing newline, 127 bytes).
"""

# Output contract: entry.txt holds the line plus one trailing newline (127 bytes total).

import os
from pathlib import Path

LINE = (
    "Everyone fears the spin cycle. I live for it: it's the only time "
    "I get to scream at 1,200 RPM and the house calls it cleaning."
)


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    with target.open("w", encoding="utf-8", newline="\n") as handle:
        handle.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
