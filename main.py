"""One-Sentence Moon Restaurant Review entry.

Candidates considered against the judge brief (review of the Moon first,
then concrete Moon-only detail, critic voice, one fresh comic idea,
well-built sentence):

1. Steak bouncing in low gravity, billed above the rocket home gram for
   gram. Fresh, but the mass/weight joke is physically shaky.
2. Earth-facing window table, rehydrated mains, regolith seasoning, the
   view as the only fresh course. Clean, but dust and the view are the
   obvious angles hundreds of entries will take.
3. Complaint taken in writing because no air carries it, then charged
   for the pen. Funny, but the Moon itself stays implicit.
4. The bill itemizes oxygen, charges the spacesuit as a second diner,
   and bills the vacuum as private-room hire. One unified idea (a bill
   gouging for survival and emptiness), escalating in three parallel
   steps to the punchline, with a star verdict, a dish actually eaten,
   and the Earth view for the room. No cheese, crater, or atmosphere
   cliche. This is the entry.
"""

import os

ENTRY = (
    "A reluctant two stars for the Moon: Earth looked splendid through "
    "the window, the rehydrated beef was merely passable, but the bill "
    "itemized my oxygen, charged my spacesuit as a second diner, and "
    "billed the vacuum as private-room hire."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 240, len(ENTRY)
    assert ENTRY.isascii()
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
