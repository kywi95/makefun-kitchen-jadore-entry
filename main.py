"""Kitchen Perfumery: An Inspired-by J'adore Recipe — entry program.

Writes the recipe entry (1-900 characters: ingredients in grams,
method, and a short safety note; no emoji, no medical claims) to
/output/entry.txt, where the bounty gate reads it. /output is
created if needed.

All ingredients are ordinary kitchen or supermarket items.

Revision note: an earlier draft leaned on rose alone and read like
potpourri. The final balance puts jasmine first (the white-floral
heart), pear peel for the bright fruity top, and only a whisper of
vanilla underneath, so the spray smells golden and clean rather
than sweet — closer to the inspiration, still made from a pantry.
"""

import os

ENTRY = (
    "Golden jasmine-pear kitchen perfume, inspired by J'adore's bright "
    "white-floral style. Ingredients: 60 g vodka (plain, unflavoured), "
    "6 g dried jasmine buds, 4 g dried rose petals (food-grade), 5 g ripe "
    "pear peel, 2 g vanilla extract, 1 g lemon zest (no pith), 20 g "
    "distilled water. Method: put jasmine, rose, pear peel and zest in a "
    "clean glass jar, cover with vodka, seal and shake daily for 7 days "
    "away from sunlight. Strain through a coffee filter, stir in vanilla "
    "and distilled water, rest 48 hours, then pour into a spray bottle. "
    "Spray on clothes or hair ends, not broken skin. Safety: flammable "
    "until dry; patch-test first; stop if irritation occurs; keep away "
    "from eyes, children and open flame."
)


def main() -> None:
    if not 1 <= len(ENTRY) <= 900:
        raise ValueError(f"Entry is {len(ENTRY)} characters; limit is 900.")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
