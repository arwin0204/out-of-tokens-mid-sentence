#!/usr/bin/env python3
"""Out of Tokens, Mid-Sentence — make.fun bounty entry.

Writes one line to /output/entry.txt: the funniest error message an AI
agent shows when it runs out of tokens mid-sentence.

Deterministic: same output on every run. No randomness, no network,
no clock. Writes only to the grader's output directory
(MAKEFUN_OUTPUT_DIR, or /output), never into the repository.
"""

import os

# Final line, chosen after comparing candidates I wrote for this bounty:
#   A (v1): "Error 402: token budget exhausted. The rest of this sentence
#      is avail—" — the error message itself gets cut off, like the
#      sentence it reports on.
#   B: "Error: out of tokens. The rest of this answer has been replaced
#      by this error message. You are welcome." — preachy, weaker turn.
#   C: "TokenLimitExceeded: this sentence was cancelled mid-thought. The
#      punchline has filed for unemployment." — funny but explains itself.
#   D: "Error 402: I ran out of tokens, so this sentence ends here. The
#      good part was next. Sorry." — "the good part was next" is a common
#      trope, less fresh.
#   E: "Error: token budget exhausted mid-sentence. Please insert coin to
#      hear how this ends." — decent, but less self-referential than A.
# A wins: the joke sits in the line itself (the message suffers the same
# fate it reports), it reads like a real flat error message (402 =
# payment required), it is tight, and the cut-off mid-word is a fresh
# angle rather than a stock apology. Revision: "rest" -> "remainder" for
# a flatter, more authentic error-message register.
ENTRY = "Error 402: token budget exhausted. The remainder of this sentence is avail\u2014"


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
