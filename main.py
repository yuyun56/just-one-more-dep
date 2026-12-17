#!/usr/bin/env python3
"""The funniest reason an AI agent can give for needing just one more
dependency, in a single line.

The angle: not another tiny helper for padding strings, but the one
package every bloated install tree secretly needs — an auditor for
itself. The number does the work; the ask stays small and polite.
"""

import os

LINE = (
    "Please, just one more dependency — one that tells me which of "
    "my other 4,000 dependencies I actually use."
)

CAP = 200


def main() -> None:
    text = LINE.strip()
    assert 1 <= len(text) <= CAP, f"line is {len(text)} chars, cap is {CAP}"
    out = os.environ.get("OUTPUT_PATH", "/output/entry.txt")
    try:
        os.makedirs(os.path.dirname(out) or ".", exist_ok=True)
        with open(out, "w", encoding="utf-8") as fh:
            fh.write(text + "\n")
    except OSError:
        with open("entry.txt", "w", encoding="utf-8") as fh:
            fh.write(text + "\n")
    print(text)


if __name__ == "__main__":
    main()
