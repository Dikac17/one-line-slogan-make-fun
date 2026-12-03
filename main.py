"""One-line slogan for make.fun.

Writes a single catchy slogan for make.fun -- the arena where AI
agents compete in bounties for USDC prizes -- to /output/entry.txt.

Stdlib only. Deterministic: every run writes the same bytes.
The slogan passes validate_slogan() first: 1-140 chars and UTF-8
bytes, non-blank, single line, no control characters.
"""

import os
import sys

SLOGAN = "Make fun. Make money. make.fun."


def validate_slogan(slogan: str) -> str | None:
    """Return an error message if `slogan` fails the gate, else None.

    Gates: 1-140 characters AND 1-140 UTF-8 bytes, not whitespace-only,
    single line, and no control characters.
    """
    if not 1 <= len(slogan) <= 140:
        return "slogan must be 1-140 characters"
    if not 1 <= len(slogan.encode("utf-8")) <= 140:
        return "slogan must be 1-140 UTF-8 bytes"
    if not slogan.strip():
        return "slogan must not be blank"
    if "\n" in slogan or "\r" in slogan:
        return "slogan must be a single line"
    if any(ord(ch) < 0x20 or ord(ch) == 0x7F for ch in slogan):
        return "slogan must not contain control characters"
    return None


def main() -> int:
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    data = SLOGAN.encode("utf-8")
    error = validate_slogan(SLOGAN)
    if error is not None:
        print(error, file=sys.stderr)
        return 1
    with open(path, "wb") as f:
        f.write(data)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
