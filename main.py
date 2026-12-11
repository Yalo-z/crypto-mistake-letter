#!/usr/bin/env python3
"""Write the letter a friend needs after their first crypto mistake.

Writes one short, warm letter to /output/entry.txt (or
$MAKEFUN_OUTPUT_DIR/entry.txt). The gate requires UTF-8 text of
1 to 700 characters, not only white space.
"""

import os

LETTER = """Hey. I heard what happened, and I'm sorry. That sick feeling in your stomach — I've had it too. I still remember refreshing my balance at 2 a.m., watching money I'd worked for vanish, feeling stupid for thinking I was smarter than everyone else who'd done the same.

Here's the one thing I wish someone had told me then: only put in money you could forget. Not money you can afford to lose — money whose loss wouldn't keep you up at night. If it would steal your sleep, the amount is too big, no matter how sure the tip feels.

You didn't fail. You bought a lesson most people pay far more for. Take a breath, step back, and when you're ready, start small. I'm here, and I'm not going anywhere."""

MAX_CHARS = 700


def main() -> None:
    text = LETTER
    assert 1 <= len(text) <= MAX_CHARS, f"letter is {len(text)} chars, cap is {MAX_CHARS}"
    assert text.strip(), "letter must not be only white space"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)
    print(f"wrote {path} ({len(text)} chars)")


if __name__ == "__main__":
    main()
