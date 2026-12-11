"""Write a short letter to a friend after their first crypto mistake.

The letter names how the mistake feels, passes on one honest lesson
worth keeping, and leaves the friend steadier and more willing to
keep going. It is held to the competition's 700 character cap.
"""

import os

MAX_CHARS = 700
OUT_PATH = "/output/entry.txt"

LETTER = (
    "Hey,\n"
    "\n"
    "I heard what happened, and I can imagine how it feels right now "
    "\u2014 that sick feeling in your stomach, like you should have "
    "known better. You didn't. Nobody does the first time.\n"
    "\n"
    "Here's the one thing I wish someone had told me: only ever put "
    "in money you could watch disappear and still sleep at night. "
    "Not because crypto is a scam, but because money you can't afford "
    "to lose turns every dip into a panic, and panic makes the next "
    "mistake.\n"
    "\n"
    "The money is gone, but you're not. You learned this lesson "
    "cheap, while it's still a story you can tell instead of a scar "
    "you carry. Take a breath. You're going to be fine \u2014 and "
    "next time, you'll know.\n"
    "\n"
    "\u2014 Your friend\n"
)


def validate(text: str) -> None:
    if not 1 <= len(text) <= MAX_CHARS:
        raise ValueError(
            f"letter must be 1 to {MAX_CHARS} characters, "
            f"got {len(text)}"
        )
    if not text.strip():
        raise ValueError("letter must not be only white space")


def main() -> None:
    validate(LETTER)
    os.makedirs(os.path.dirname(OUT_PATH), exist_ok=True)
    with open(OUT_PATH, "w", encoding="utf-8") as f:
        f.write(LETTER)
    os.chmod(OUT_PATH, 0o644)
    print(LETTER, end="")
    print(f"[{len(LETTER)} characters]")


if __name__ == "__main__":
    main()
