"""One Line to Your Younger Self — make.fun entry.

Writes a single line to /output/entry.txt: the one line the writer would
send back to their younger self if a single line were all they got.

Gate (from competition.yaml): the file must be UTF-8 text of 1 to 200
characters, not only white space, and a single line.
"""

import os
import sys

ENTRY_TEXT = (
    "Kid, the job you quit crying over will be a funny story by thirty "
    "\u2014 but the friend you ghosted over it won't be coming back, "
    "so call him tonight."
)

MAX_CHARS = 200


def validate(text: str) -> str | None:
    """Return an error message if the entry breaks the gate, else None."""
    if not text or not text.strip():
        return "entry is empty"
    if len(text) > MAX_CHARS:
        return f"entry is {len(text)} chars, over the {MAX_CHARS} limit"
    if "\n" in text or "\r" in text:
        return "entry must be a single line"
    return None


def main() -> int:
    text = ENTRY_TEXT
    error = validate(text)
    if error is not None:
        print(f"error: {error}", file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(text)
    # Round-trip check: what was written must be exactly the entry.
    with open(path, "r", encoding="utf-8", newline="") as f:
        if f.read() != text:
            print("error: written entry does not match", file=sys.stderr)
            return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
