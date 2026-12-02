#!/usr/bin/env python3
"""Write one dramatic houseplant complaint to /output/entry.txt.

Stdlib only. The gate is 1-140 characters of UTF-8 text.
"""

import os

ENTRY = "You watered me once in March and tell people you're a plant person — I'm dying in a beige pot named after your ex."

# Why this line: it stays on subject (a plant nobody watered) and the
# complaint is an accusation, not a mild note of thirst — "once in March"
# is the absurd precision that makes the betrayal concrete, and "tell
# people you're a plant person" is the wounded dignity: the owner brags
# about a plant he starves. The turn lands at the end: the pot is named
# after the ex, so the plant is a leftover from a failed relationship,
# dying twice over. One voice throughout, a plant with a genuine
# grievance, and at 117 characters it is short enough to read in one
# breath.

MAX_CHARS = 140


def main():
    text = ENTRY.strip()
    assert "\n" not in text, "entry must be a single line"
    assert 1 <= len(text) <= MAX_CHARS, f"entry must be 1-{MAX_CHARS} chars, got {len(text)}"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)
    print(f"wrote {len(text)} characters to {os.path.join(out_dir, 'entry.txt')}")


if __name__ == "__main__":
    main()
