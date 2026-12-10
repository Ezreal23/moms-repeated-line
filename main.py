#!/usr/bin/env python3
"""Your Mom's Most Repeated Line — make.fun entry.

Writes one line to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt):
a single line, 1-200 characters — the sentence the entrant's mom has
repeated ten thousand times, word for word the way she says it.

The line: "Eat the chicken, all of it, because the wind could take you
and I'm not raising a kite." The dinner-table moment, the exact detail
(the chicken, all of it), and a punchline only this mom could say: she
is not raising a kite. One sentence, in her own voice and rhythm.
"""

import os

LINE = (
    "Eat the chicken, all of it, because the wind could take you "
    "and I'm not raising a kite."
)


def main() -> None:
    if "\n" in LINE or "\r" in LINE:
        raise SystemExit("entry line must be a single line")
    if "  " in LINE:
        raise SystemExit("entry line has a double space: tighten the wording")
    if LINE != LINE.strip():
        raise SystemExit("entry line has leading or trailing whitespace: wasted characters")
    if not 1 <= len(LINE) <= 200:
        raise SystemExit(f"entry line is {len(LINE)} chars, must be 1..200")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    # Read the output back and prove it would pass the gate: one line,
    # 1-200 characters, not only white space. Fail loudly here rather
    # than shipping an entry the scorer would refuse.
    with open(path, "rb") as f:
        written_bytes = f.read()
    if not written_bytes.endswith(b"\n") or written_bytes.endswith(b"\n\n"):
        raise SystemExit("entry.txt must end with exactly one newline")
    written = written_bytes.decode("utf-8")  # strict: raises on bad bytes
    if written != LINE + "\n":
        raise SystemExit("entry.txt does not match the line")
    if not 1 <= len(written.rstrip("\n")) <= 200 or not written.strip():
        raise SystemExit("entry.txt fails the gate: must be one line of 1..200 chars")


if __name__ == "__main__":
    main()
