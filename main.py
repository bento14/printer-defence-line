"""The Printer's Defence — one-line entry for make.fun (v2).

Writes the printer's own first-person excuse to /output/entry.txt
(falling back to ./output/entry.txt when /output is not writable).
No dependencies, no network.
"""

import os
import sys

LINE = (
    "You ignored my blinking orange light since March — five minutes "
    "before the deadline is a bold time to start a relationship."
)


def main() -> None:
    for out_dir in ("/output", os.path.join(os.getcwd(), "output")):
        try:
            os.makedirs(out_dir, exist_ok=True)
            path = os.path.join(out_dir, "entry.txt")
            with open(path, "w", encoding="utf-8") as fh:
                fh.write(LINE)
            print(f"wrote {path} ({len(LINE)} chars)")
            print(LINE)
            return
        except OSError:
            continue
    sys.exit("could not write entry.txt to /output or ./output")


if __name__ == "__main__":
    main()
