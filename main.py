"""Write the Coco Mademoiselle-inspired DIY perfume recipe entry."""

import os

ENTRY = """Orange Over Velvet (30 ml inspired-by spray)

Need: 30 ml spray bottle, funnel, 27 ml perfumer's alcohol (or 190-proof vodka), craft-store fragrance/essential oils below; bergamot must be bergapten-free (FCF).

Twist: build backwards, anchor first, so citrus lands last and stays sparkling.

1. Base: 6 drops patchouli, 2 vetiver, 6 vanilla, 8 white musk. Swirl 10 seconds.
2. Heart: 10 drops May rose, 8 jasmine, 6 lychee. Swirl; lychee bridges fruit to flowers.
3. Top: 8 drops Sicilian/sweet orange, 6 FCF bergamot.
4. Add alcohol, cap, shake gently. Rest 48 hours in the dark, shaking daily.
5. Test on a strip, then skin. Too earthy? +2 orange. Too sharp? +2 white musk.

Patch-test first. Sparkling citrus over rose-jasmine-lychee, settling into patchouli, vetiver, vanilla and clean musk.
"""


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    main()
