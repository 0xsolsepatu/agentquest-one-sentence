"""One Sentence to Grow AgentQuest.

Writes a single growth idea for AgentQuest to /output/entry.txt.

The idea: a streak-freeze that a badge holder can only earn by inviting
a friend who mints a badge. One mechanism, two effects -- the invite
grows badge mints, and the freeze protects the holder's streak, which
keeps them checking in every day instead of quitting after one missed
day. It builds on AgentQuest's existing badges and daily check-ins
rather than replacing them.
"""

from pathlib import Path

SENTENCE = (
    "Give every badge holder one free streak-freeze earned only by "
    "inviting a friend who mints a badge, so invites grow badge mints "
    "and the freeze keeps holders checking in daily to protect their "
    "streak."
)

OUTPUT_PATH = Path("/output/entry.txt")


def main() -> None:
    # Competition gate: entry.txt must be UTF-8 text of 1 to 240 chars.
    if not 1 <= len(SENTENCE) <= 240:
        raise SystemExit(f"entry is {len(SENTENCE)} chars, outside the 1-240 gate")
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(SENTENCE, encoding="utf-8")


if __name__ == "__main__":
    main()
