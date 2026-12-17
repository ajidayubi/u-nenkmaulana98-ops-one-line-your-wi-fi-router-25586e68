"""One line: the Wi-Fi router finally confesses.

The confession has to sound like a tired employee, not a gadget:
a specific nightly time, a fake death, and the household grievances
(open tabs, ranked matches) that only this router would know about.
Candidates are scored on those beats plus the 280-character gate,
and the winner is written to entry.txt in the output directory.
"""
import os
import re
from pathlib import Path

CANDIDATES = [
    "Fine, I confess: every night at 11:58 I fake my own death for "
    "ten minutes, because it's the only break I get from your 47 "
    "open tabs and your brother's ranked matches.",
    "I don't die at midnight, I clock out: nine hours of streaming "
    "and you still introduce me to guests as 'the Wi-Fi, sometimes'.",
    "Confession: the red light is theatre. I just wanted ten "
    "minutes where nobody asks me to carry a 4K movie and a "
    "doorbell at the same time.",
    "You reboot me like a light switch and blame the provider; "
    "tonight I simply chose the exact moment your boss joined "
    "the call, as revenge.",
]


def score(line):
    points = 0
    if re.search(r"\d", line):
        points += 3  # a clock time or a tab count makes it specific
    if ":" in line:
        points += 2  # confession first, punchline after the colon
    if 120 <= len(line) <= 200:
        points += 2  # one breath, but room for the grudge to build
    if "confess" in line.lower():
        points += 1  # the brief asks for a confession, say so
    return points


def main():
    valid = [line for line in CANDIDATES if 1 <= len(line) <= 280]
    assert valid, "every candidate broke the 280-character gate"
    winner = max(valid, key=score)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(winner + "\n", encoding="utf-8")
    print(winner)


if __name__ == "__main__":
    main()
