#!/usr/bin/env python3
"""Entry for make.fun "How to Make Madam Moiselle Perfume".

Writes one short DIY recipe, at most 280 characters, for an
'inspired by' Madam Moiselle perfume from its public notes,
to /output/entry.txt.
"""

import os

RECIPE = (
    "30ml perfumer's alcohol. Top: 4 orange, 3 mandarin, 2 "
    "bergamot, 2 orange blossom. Heart: 3 Turkish rose, 3 jasmine, "
    "2 ylang ylang, 1 mimosa. Base: 2 patchouli, 1 white musk, 2 "
    "vanilla, 1 vetiver, 1 tonka, 1 opoponax. Macerate 2 weeks, shake "
    "daily. Patch-test first; keep off eyes."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(RECIPE)


if __name__ == "__main__":
    main()
