"""The Funniest One-Line Excuse for Forgetting a Birthday.

Candidate lines drafted fresh in this session:
1. "I remembered at 11:47pm, panicked, and spent 13 minutes arguing with a
   bakery robot that insisted 'Happy Birthday' needed a surname -- by the
   time I won, you'd aged a whole day."
   Rejected: funny, but the robot argument needs a beat too long to land.
2. "I bought 36 candles to be safe, lit one to test it, and the smoke
   alarm summoned the fire brigade -- who confiscated your cake as
   evidence and me as a repeat offender."
   Chosen: concrete number/object (36 candles), fast escalating absurdity
   (test flame -> alarm -> brigade -> confiscated cake), and a
   self-incriminating final twist ("repeat offender") in tight wording.
3. "I hid your present so well in March that I've since moved house
   twice, and the new tenants just sent me a thank-you card for their
   anniversary gift."
   Rejected: neat twist, but it excuses a lost present, not forgetting
   the birthday itself, so it fits the brief less exactly.

Writes exactly one line (max 200 characters) to entry.txt inside
MAKEFUN_OUTPUT_DIR (the grader sets it to /output).
"""

import os

EXCUSE = (
    "I bought 36 candles to be safe, lit one to test it, and the smoke "
    "alarm summoned the fire brigade \u2014 who confiscated your cake as "
    "evidence and me as a repeat offender."
)


def main():
    # Gate guard: exactly one line, at most 200 characters.
    assert "\n" not in EXCUSE and len(EXCUSE) <= 200, len(EXCUSE)
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(EXCUSE + "\n")


if __name__ == "__main__":
    main()
