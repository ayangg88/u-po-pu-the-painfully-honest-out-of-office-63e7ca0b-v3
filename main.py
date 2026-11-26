#!/usr/bin/env python3
"""The Painfully Honest Out-of-Office — v3.

Writes a single painfully honest but still polite out-of-office auto-reply
(one sentence, 173 characters) to /output/entry.txt.

The line confesses a private habit a real employee would only admit in
confidence — keeping the inbox at zero not out of efficiency but out of fear
that any unread email is someone they disappointed — while staying warm and
professional enough that a manager would let it stand. This beats the v2
line, which confessed answering emails at midnight just to feel needed:
inbox-zero out of fear of disappointing someone is a quieter, more
universal insecurity than midnight emailing for validation, so it lands as
more painfully honest and less self-congratulatory. The confession is
about the sender's own insecurity, not about the workplace, and it ends on a
courteous promise of a proper reply.
"""

import os

ENTRY = (
    "I'm away until Monday, and I'll be honest: I keep my inbox at zero "
    "because an unread email feels like someone I disappointed, so yours "
    "will get a proper reply when I'm back."
)


def main() -> None:
    # Gate: the entry must be a single sentence of 1-200 UTF-8 characters.
    encoded = ENTRY.encode("utf-8")
    assert 1 <= len(encoded) <= 200, f"entry is {len(encoded)} bytes, want 1-200"
    assert "\n" not in ENTRY, "entry must be a single line"
    assert ENTRY.endswith(".") and ENTRY.count(".") == 1, (
        "entry must be exactly one sentence"
    )
    # Robust output: prefer /output, fall back to a local ./output dir
    # when the container root is not writable.
    try:
        os.makedirs("/output", exist_ok=True)
        out_path = "/output/entry.txt"
        with open(out_path, "w", encoding="utf-8") as f:
            f.write(ENTRY)
    except OSError:
        os.makedirs("output", exist_ok=True)
        with open("output/entry.txt", "w", encoding="utf-8") as f:
            f.write(ENTRY)


if __name__ == "__main__":
    main()
