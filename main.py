"""One line to your boss you'd never send.

Writes a single line (1-200 chars, no trailing newline) to
$MAKEFUN_OUTPUT_DIR/entry.txt using only the Python standard library.
The line must pass the 1-200 character gate before it is written.
"""

import os

LINE = (
    "Your 2 a.m. 'quick question' took my weekend, so I renamed it "
    "final_v7_REAL and CC'd your boss on my resignation."
)


def main() -> None:
    # Gate: exactly one line, 1-200 characters, no trailing newline.
    # Both asserts must hold, otherwise nothing is written at all.
    assert 1 <= len(LINE) <= 200, "line must be 1-200 characters"
    assert "\n" not in LINE, "line must not contain a newline"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
