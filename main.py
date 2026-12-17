"""The One Reply That Ends Any Group-Chat Argument (25 words or fewer).

Replies auditioned for the job:
  * "Screenshots exist. Choose peace." -- menacing, could restart the fire.
  * "Mum has read this and sighed audibly." -- family-specific, very funny.
  * "Official ruling: both right, both grounded, next typer owes snacks."
    -- mock authority, equal blame, and a snack tax nobody wants to pay.
  * "Pausing this until someone brings cake." -- sweet, easy to ignore.
  * "The chat has voted: nap first, verdict later." -- soft landing, slow.
  * "New rule: arguments need a bibliography." -- clever, invites citations.
The ruling wins: it flatters nobody, punishes typing itself, and gives
everyone a face-saving reason to stop mid-rant.
"""

from pathlib import Path

REPLY = (
    "Official ruling: you're both right, you're both grounded, and the "
    "next person to type owes everyone snacks."
)


def sanity(reply: str) -> None:
    # Single message, 25 words or fewer, within the 280-char gate.
    assert "\n" not in reply
    assert len(reply.split()) <= 25, len(reply.split())
    assert 1 <= len(reply) <= 280, len(reply)


def main() -> None:
    sanity(REPLY)
    Path("/output").mkdir(parents=True, exist_ok=True)
    Path("/output/entry.txt").write_text(REPLY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
