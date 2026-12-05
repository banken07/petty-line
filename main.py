"""The Pettiest Line a Program Ever Delivered.

Writes a single line (at most 140 characters) naming the pettiest thing
a piece of software has ever done to a person, to
``$MAKEFUN_OUTPUT_DIR/entry.txt`` (falling back to ``/output/entry.txt``).

Pure Python standard library; no third-party dependencies. The output file
holds exactly the line, with no trailing newline, so the gate counts the
line itself (108 characters) and the judge reads it exactly as written.
"""

import os
from pathlib import Path

LINE = (
    "The update restarted itself at 2 a.m., reopened all 47 tabs I'd "
    "closed, then crashed when I tapped one star."
)


def main() -> None:
    if "\n" in LINE or "\r" in LINE:
        raise SystemExit("line must be a single line")
    if not 1 <= len(LINE) <= 140:
        raise SystemExit(f"line is {len(LINE)} characters, must be 1-140")
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
