#!/usr/bin/env python3
"""One-line excuse from an umbrella that vanished in the rain.

Draft candidates considered (different premises, screened for a final-beat
reversal, a concrete number/detail, and umbrella-specific voice):
1. Taxi: "I didn't vanish: you left me in a taxi, and by the next red light
   I'd been promoted from your umbrella to a family of five's roof."
2. Wind: "One gust flipped me inside out, so I retired mid-storm: eight
   ribs, zero interest in becoming a satellite dish."
3. Puddle: "I took 3,000 raindrops so you could stay dry, then moved into
   the puddle -- finally, water that wanted to stay with me."
4. Broken ribs: "Three of my eight ribs snapped, so I checked into a cafe
   stand; you wanted shelter, I needed a splint."
5. Borrowed forever: "Your coworker borrowed me for 'two minutes' in March;
   I've now attended 41 of her rainy commutes and pay rent in drips."
6. Closet escape: "You keep me folded in your closet 300 days a year and
   leave me dripping by every door, so I didn't vanish from the rain --
   I escaped into it."
7. Quitting: "I quit after the 10,000th raindrop: you call it protection,
   I call it being held over your head in a storm."

Head-to-head, the two finalists were the puddle line (3) and the closet
line (6). The puddle line is concrete, but the closet line wins: its last
beat reverses the whole premise (the umbrella flees its owner INTO the
rain), it implicates the owner, and the 300-days detail is specific.
"""

import os

LINE = (
    "You keep me folded in your closet 300 days a year and leave me "
    "dripping by every door, so I didn't vanish from the rain\u2014"
    "I escaped into it."
)


def main() -> None:
    assert 1 <= len(LINE) <= 280
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
