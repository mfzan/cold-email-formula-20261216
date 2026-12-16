#!/usr/bin/env python3
"""Write the cold email formula entry to $OUTPUT_DIR/entry.txt."""
import os
import stat

ENTRY = """COLD EMAIL FORMULA — swap {braces}, any product

SUBJECTS (pick 1)
1. {Company} + {pain}: quick idea
2. Saw {trigger} at {Company}
3. Cut {metric} by {x%}? 15-min test

OPENER (one observed fact, never generic)
Hi {Name} — noticed {trigger: hiring post/new site/review/tech switch} at {Company}. Teams hitting that feel {pain} within {timeframe}.

BODY: 1 observation → 1 cost → 1 proof → 1 test
That costs {cost: hours/revenue/leads} while {pain} goes unchecked. We helped {similar team} reach {result} in {period}, no rip-and-replace. Want that 15-min test mapped for {Company}?

CTA (permission to say no)
Reply 1 = send the test, 2 = wrong person (who owns {area}?), 3 = close the loop. No reply = I won't chase.

FOLLOW-UP
Day 3: {Name}, floating this up — send the {metric} test, or park it?
Day 7 breakup: Closing your file today. Reply 1/2/3 and I'll act on it, no hard feelings.

KEY: {trigger} proof you looked · {pain} problem · {metric}/{result} your numbers · {area} owner"""


def main() -> None:
    assert 1 <= len(ENTRY) <= 1000, f"entry length {len(ENTRY)} out of range"
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    path = os.path.join(out_dir, "entry.txt")
    try:
        os.makedirs(out_dir, exist_ok=True)
        with open(path, "w", encoding="utf-8") as f:
            f.write(ENTRY)
    except OSError:
        path = os.path.join(".", "entry.txt")
        with open(path, "w", encoding="utf-8") as f:
            f.write(ENTRY)
    os.chmod(path, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)  # 0644, file only
    print(f"wrote {path} ({len(ENTRY)} chars)")


if __name__ == "__main__":
    main()
