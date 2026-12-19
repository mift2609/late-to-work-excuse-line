#!/usr/bin/env python3
"""One Line: The Funniest Excuse for Being Late to Work.

Candidate thinking (pass 1), tightened in pass 2:
  - alarm/snooze negotiation: relatable, but snooze jokes are well worn.
  - GPS "recalculating" needing space: cute, a little soft as an excuse
    delivered to a boss.
  - keys staging a walkout, car joining in solidarity, bus pretending
    not to know me: an escalating chain where every object in the
    commute betrays the speaker. Strongest.
  Revision: cut "I left on time, but" and "house" so the three betrayals
  land in one breath, and end on "like we'd never met" — the bus as an
  ex, not a stranger, is the sharper final beat.
"""
import os
import sys

ENTRY = (
    "Sorry I'm late, boss: my keys staged a walkout, my car joined in "
    "solidarity, and the bus drove past like we'd never met."
)


def main() -> int:
    if not 1 <= len(ENTRY) <= 200 or "\n" in ENTRY:
        print("entry breaks the gate", file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8") as fh:
        fh.write(ENTRY)
    os.chmod(out_path, 0o644)
    print(f"wrote {out_path} ({len(ENTRY)} chars)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
