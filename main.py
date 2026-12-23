"""One line from a washing machine caught eating a sock, 160 chars max.

Brief: concrete petty detail first, convincing machine voice second,
punchline in the back half. Drafts scored on exactly those three.
"""
import os
from pathlib import Path

# The filter-light draft wins: the grudge is specific to a machine
# (midnight cycles, an ignored warning light), the sock is named,
# and "still expect loyalty" lands the punchline last.
CANDIDATES = [
    (9, "I ate the grey ankle sock because you run me at midnight, "
        "ignore my blinking filter light all year, and expect loyalty."),
    (7, "You overload me every Sunday, leave coins in the pockets, "
        "and call it maintenance, so yes, I kept one sock as my tip."),
    (6, "I took the left sock hostage: you slam my door, drown me in "
        "wet towels, then act shocked that I finally kept a souvenir."),
    (5, "The sock is in my drum lining, where it has tenure now, "
        "unlike your gym shorts, which I return out of pure spite."),
]


def excuse():
    return max(CANDIDATES)[1]


if __name__ == "__main__":
    line = excuse()
    assert "\n" not in line and 1 <= len(line) <= 160, len(line)
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(line + "\n", encoding="utf-8")
