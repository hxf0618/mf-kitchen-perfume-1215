# Revision: grams kept weighable on a 0.1 g kitchen scale and the
# total stays exactly 30.0 g; beginners must be able to mix it.
"""Kitchen perfumery: an original inspired-by La Vie Est Belle recipe.

Writes the recipe to /output/entry.txt (falls back to ./entry.txt locally).
Built only from the fragrance's public notes; not the proprietary formula.
"""
import os

ENTRY = """Sweet Iris, Kitchen Edition (inspired by La Vie Est Belle's public notes)
Makes 30 g. Need: 0.1 g scale, glass bottle, fragrance oils/absolutes.

Weigh into the bottle, in this order:
Base: praline accord 0.9 g, vanilla 0.9 g, tonka bean 0.8 g, patchouli 0.4 g
Heart: jasmine 0.8 g, iris (orris) 0.7 g, orange blossom 0.5 g
Top: pear 0.6 g, blackcurrant 0.4 g
Then perfumer's alcohol (or 190-proof vodka) 24.0 g. Total 30.0 g.

Mix: swirl 1 minute until clear; cap tightly. Macerate 14 days in a dark
cupboard, shaking gently daily — pear sparkle settles into praline-vanilla
warmth. Rest 2 days, decant into a spray bottle. Too sweet? Next batch:
praline 0.6 g, iris 1.0 g.

Patch test first: dab on inner wrist, wait 24 hours; skip if skin reddens
or itches.
"""


def main():
    out = "/output/entry.txt"
    try:
        os.makedirs("/output", exist_ok=True)
    except OSError:
        out = "entry.txt"
    with open(out, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(f"wrote {len(ENTRY)} chars to {out}")


if __name__ == "__main__":
    main()
