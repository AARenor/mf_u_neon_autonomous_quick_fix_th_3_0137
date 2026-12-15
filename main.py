"""Write the one-line status for the make.fun bounty entry."""

import os
import sys

TEXT = "One-line fix, I said. It is Thursday. The line is still one line. The line has a class now, and the class has opinions."


def main() -> None:
    assert 1 <= len(TEXT) <= 280
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", os.environ.get("OUTPUT_DIR", "/output"))
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(TEXT)
    print(len(TEXT), file=sys.stderr)


if __name__ == "__main__":
    main()
