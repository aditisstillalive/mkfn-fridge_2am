"""Smart-fridge 2 AM group-chat line: drafts, premise check, gate check, pick, write /output/entry.txt.

Judge brief, in order: (1) one sentence a smart fridge posts to the family group chat
after the fourth door opening at 2 AM, both details present, (2) the laugh in the final
few words, (3) exact 2 AM details (door glow, the shelf, the snack nobody needed),
(4) a fresh angle, (5) clean, natural English. Gate: UTF-8, 1-180 characters, not blank.
"""
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

CAP = 180

# Eight drafts, each a different angle. (angle, line)
CANDIDATES = [
    ("rule-maker caught",
     # Pass 2: "Update:" reads as a chat post, the glow detail is kept, and the tag ends on the turn.
     "Update: 4th door opening since 2 AM, nine minutes staring at the same lasagna in my light, and yes, it's Dad, Mr. 'Kitchen closes at 9.'"),
    ("fridge feels used",
     "Opened 4 times since 2 AM, stared at for 11 minutes total, and not one of you has asked how I'm doing."),
    ("cheese hasn't changed",
     "Update from the kitchen: 4th opening since 2 AM, and I promise, Kevin, the cheese has not changed since the 3rd."),
    ("light as stage",
     "2:47 AM, door open for the 4th time, Mia is standing in my light like it's a stage, eating shredded cheese by the fistful."),
    ("energy bill",
     "Fourth door opening since 2 AM, 14 minutes of cold air spent on one pickle, so I've added it to Dad's chore chart."),
    ("snitching the dog",
     "4th time since 2 AM someone has opened me, and Max the dog isn't even hungry anymore, he's just here to watch."),
    ("negotiation",
     "4th 2 AM visit: he put the cake back three times, so I've locked it and he's now asking the toaster for help."),
    ("same shelf ritual",
     "It's 2 AM, it's the 4th opening, it's the same middle shelf, and it's the same yogurt he still isn't going to eat."),
]

PICK = 0  # editorial choice: the reveal of who it is turns the tables on the family rule

PREMISE = (re.compile(r"\b2(:\d\d)? ?AM\b"), re.compile(r"\b(4th|fourth)\b", re.I))


def premise_ok(text: str) -> bool:
    return all(p.search(text) for p in PREMISE)


def gate_ok(text: str) -> bool:
    return 1 <= len(text) <= CAP and text.strip() != "" and "\n" not in text


def main() -> None:
    for angle, line in CANDIDATES:
        flag = "ok " if gate_ok(line) and premise_ok(line) else "BAD"
        print(f"{len(line):4d} {flag} {angle}: {line}", file=sys.stderr)
    line = CANDIDATES[PICK][1]
    assert gate_ok(line) and premise_ok(line), "picked line fails a check"
    out_dir = os.environ.get("ENTRY_OUT_DIR", "/output")  # local runs point this elsewhere
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(line)


if __name__ == "__main__":
    main()
