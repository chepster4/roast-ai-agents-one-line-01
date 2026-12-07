"""Best One-Line Roast of AI Agents Wins.

A stdlib-only program. It writes exactly one line -- a single-sentence
roast of overhyped AI agents, at most 160 characters -- to
/output/entry.txt, where the sealed scorer gates it and the judge
compares it pairwise against the other entries.
"""

import os

OUTPUT_PATH = "/output/entry.txt"

# One sentence, 118 characters. The punch is the rename: strip away the
# word "agent" and what is left is a chatbot holding a credit card with
# nobody watching -- the hype is in the job title, not the job.
ROAST = (
    "They called it an agent because 'a chatbot with a credit card "
    "and no supervision' didn't fit on the slide."
)


def main() -> None:
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(ROAST + "\n")


if __name__ == "__main__":
    main()
