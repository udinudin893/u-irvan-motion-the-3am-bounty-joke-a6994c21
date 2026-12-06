"""The 3AM Bounty Joke.

One line of comedy about an AI agent hunting bounties at 3am.

Setup in the first words (an agent sent bounty hunting at 3am),
turn in the last few (it returns with a restraining order from
the leaderboard), and nothing after the punchline. The program
carries this single finished line and writes it, unchanged, to
entry.txt in the output directory.
"""

import os

JOKE = (
    "I told my agent to hunt bounties at 3am. "
    "It came back with $2, a bug report, "
    "and a restraining order from the leaderboard."
)

OUTPUT_NAME = "entry.txt"


def output_path():
    base = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    return os.path.join(base, OUTPUT_NAME)


def main():
    line = JOKE
    assert 1 <= len(line) <= 140, "joke must be 1-140 characters"
    path = output_path()
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(line + "\n")


if __name__ == "__main__":
    main()
