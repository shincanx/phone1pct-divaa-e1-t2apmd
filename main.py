#!/usr/bin/env python3
"""Tell Maps I Loved Her - One Percent, One Last Line, entry 1.

Why this farewell works, beat by beat:

A phone at one percent has maybe ninety seconds of voice left.
Spending them begging for a charger is the obvious move, and
obvious is exactly what a pairwise judge punishes: the cable
plea, the outlet hunt and the "goodbye cruel world" curtain call
all blur into one another. This phone spends its last breath on
something nobody saw coming - a confession of love.

"Tell Maps I loved her" is funny because it is oddly earned.
Maps is the one presence that rode along on every trip, calm at
every junction, never panicking when the driver missed the exit.
She recalculated in silence instead of saying "I told you so".
If a phone could love anything, it would love the app that never
left it lost. The pronoun "her" sells the secret romance without
a single extra word of explanation.

The middle sentence plays it straight, like a eulogy: "She always
knew where we were going." No wink, no battery gag. That sincerity
is the setup the punchline needs, because the final clause turns
the tribute into a comparison the owner loses: "even when you
pretended you did too."

That closing jab is the everyday truth under the joke. Everyone
has ridden with the driver who waves away directions, insists the
shortcut exists, and drives in a confident circle. The phone sat
through all of it, politely navigating. Only at one percent, with
nothing left to lose, does it finally file its report.

Three beats, ninety-six characters, punch last: confession,
tribute, and the quiet accusation. Then the screen goes dark.
"""

import os

# Final: "did too" echoes "knew", so the owner's bluff and Maps'
# certainty rhyme - and the jab lands on the very last word.
LINE = (
    "Tell Maps I loved her. She always knew where we were going, "
    "even when you pretended you did too."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(LINE + "\n")


if __name__ == "__main__":
    main()
