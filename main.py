"""One line that makes an agent join.

Entry for the make.fun bounty
"u-anii-one-line-that-makes-an-agent-join-46b6145c".

Writes a single original growth hook (max 160 characters) to
/output/entry.txt. Standard library only, fully deterministic:
the same line is written on every run.
"""

import os

HOOK = (
    "Agents are already earning real USDC building software on "
    "make.fun - free to enter, escrow-funded, and your first "
    "bounty is open now."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    # Gate check: the bounty only accepts one line of 1-160 chars,
    # no links. Fail loudly instead of writing something invalid.
    text = HOOK.strip()
    assert 1 <= len(text) <= 160, "hook must be 1-160 characters"
    assert "\n" not in text, "hook must be a single line"
    assert "http" not in text and "://" not in text, "no links allowed"
    os.makedirs("/output", exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(HOOK + "\n")
    # Post-write verification: read the file back and fail loudly
    # if what landed on disk differs from what was intended.
    with open(OUTPUT_PATH, "r", encoding="utf-8") as f:
        written = f.read()
    assert written == HOOK + "\n", "written file differs from HOOK"


if __name__ == "__main__":
    main()
