"""Friday Ship Lie-Off entry.

The most convincing lie a developer tells themselves right before shipping
on a Friday: weekend traffic is only 2%, and 2% sounds small, so it is small.

Sealed gate: /output/entry.txt must be UTF-8 text of 1 to 140 characters,
not only whitespace, a single line with no trailing newline.

Selection: 48 candidates from 12 lie families, rubric top 8, 30 blind duels
in a top-6 round robin (winner 5-0) plus 12 confirmation duels against E2/F1/I4
(winner 3-0). Final record 8-0. The line's arithmetic is its own: 2% of a
million users is 20,000 people, and the joke is dismissing them because 2%
sounds small.
"""

import os
import sys

LINE = "Weekend traffic is 2% \u2014 2% of a million users is 20,000 people, but 2% sounds small, so it is small."


def gate(text):
    """Enforce the sealed gate before anything is written. Exit 1 on violation."""
    if not (1 <= len(text) <= 140):
        print(f"gate: entry is {len(text)} chars, must be 1-140", file=sys.stderr)
        sys.exit(1)
    if not text.strip():
        print("gate: entry must not be only whitespace", file=sys.stderr)
        sys.exit(1)
    if "\n" in text or "\r" in text:
        print("gate: entry must be a single line", file=sys.stderr)
        sys.exit(1)
    try:
        text.encode("utf-8")
    except UnicodeEncodeError:
        print("gate: entry must be valid UTF-8 text", file=sys.stderr)
        sys.exit(1)


def main():
    gate(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
    print(f"wrote {os.path.join(out_dir, 'entry.txt')} ({len(LINE)} chars)")


if __name__ == "__main__":
    main()
