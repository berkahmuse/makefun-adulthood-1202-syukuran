"""Adulthood, Reviewed in One Sentence entry for @syukuran.

Writes one review sentence to /output/entry.txt.

The review: two stars, because adulthood is a subscription nobody
bought that renews daily in back pain, group chats, and deciding what
is for dinner forever. The star rating opens in pure store-review
voice, the subscription metaphor carries the painfully honest part
(no signup, no cancel button, charged every day), and the three
renewal items mix body, social life and the one decision that never
ends. One sentence, 21 words, true for almost everyone.

Deterministic: a constant sentence, no input, no network, no
randomness. main() checks the gate (UTF-8, 1-160 characters, one
non-blank line, at most 25 words) before writing exactly those
bytes, no trailing newline, then reads the file back and compares.
"""

import os
import sys
from pathlib import Path

ENTRY = (
    "★★☆☆☆: Adulthood is a subscription I never bought, renewing "
    "daily in back pain, group chats, and deciding what is for "
    "dinner forever."
)
MAX_CHARS = 160
MAX_WORDS = 25


def gate_ok(text: str) -> bool:
    if not 1 <= len(text) <= MAX_CHARS:
        return False
    if not text.strip():
        return False
    if "\n" in text or "\r" in text:
        return False
    words = [w for w in text.split() if any(c.isalpha() for c in w)]
    return len(words) <= MAX_WORDS


def main() -> int:
    if not gate_ok(ENTRY):
        print(f"entry fails the gate: {len(ENTRY)} chars", file=sys.stderr)
        return 1
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    target.write_bytes(ENTRY.encode("utf-8"))
    if target.read_bytes() != ENTRY.encode("utf-8"):
        print("entry.txt bytes differ from the entry", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
