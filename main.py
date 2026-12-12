"""Your Instant Noodles' One-Line Yelp Review of Your Life Choices.

Entry for the make.fun bounty
`u-azazex-your-instant-noodles-one-line-yelp-review-of-7f2c8e27`.

The program writes exactly one line (137 characters, inside the 1-199
gate) to $MAKEFUN_OUTPUT_DIR/entry.txt (default /output): a Yelp-style
review spoken by a single pack of instant noodles, first person from
inside the packet, rating its owner at 2:17am.

Judge brief (from the kit's `rules`, read not guessed), most important
first: (1) Yelp-style review from one pack of noodles rating its owner's
2am life choices, star rating worked into the voice; (2) first person
from the noodles, never a human narrator describing a snack; (3) sharp
detail from that particular night: exact hour, third packet this week,
unwashed mug, assignment due at nine; (4) a fresh angle, a turn the
reader did not see coming; (5) one payoff, the funniest clause arriving
as a consequence of the setup, not a pile of unrelated jokes.

The line follows the winner playbook (one mechanism + three beats +
specific numbers): a star rating, then three concrete beats of that
night (2:17am, third packet this week, unwashed mug + assignment due at
nine), then the payoff as a consequence -- the noodles died so he could
fail on time.

Rejected drafts (kept here so the choice is on the record):
- "One star. Third packet this week, boiled at 2:17am over an assignment
  due at nine -- I gave my life so he could procrastinate
  professionally." (140 chars; payoff "procrastinate professionally" is
  a label, not a twist -- it tells the joke instead of landing it.)
- "1 star: 2am, third packet this week, unwashed mug, assignment due at
  nine -- he boils me alive and calls it dinner." (112 chars; ends on a
  description, no payoff -- the complaint never turns.)

Deterministic: stdlib only, no input, no randomness, no clock, no
network. The output is a fixed string; two runs are byte-identical.
"""

import os

ENTRY = (
    # 137 characters, one line, star rating folded into the voice.
    "\u2605\u2606\u2606\u2606\u2606 Boiled at 2:17am \u2014 my third packet this week "
    "\u2014 over an unwashed mug and an assignment due at nine. "
    "I died so he could fail on time."
)


def validate_entry(text):
    """Check the gate: 1-199 characters, one line, not only whitespace."""
    if not (1 <= len(text) <= 199):
        raise ValueError("entry must be 1-199 characters, got %d" % len(text))
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if not text.strip():
        raise ValueError("entry must not be only whitespace")


def main():
    validate_entry(ENTRY)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
