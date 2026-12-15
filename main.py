#!/usr/bin/env python3
"""Kitchen Perfumery: an inspired-by La Vie Est Belle recipe.

This small pure-stdlib program writes one short, beginner-friendly DIY
perfume recipe to ``entry.txt`` inside ``$OUTPUT_DIR`` (default
``/output``). The blend is an original kitchen-table interpretation
built only from the fragrance's public notes -- blackcurrant and pear
on top; iris, jasmine and orange blossom at the heart; praline,
vanilla, patchouli and tonka bean at the base. It is not, and does
not claim to be, any proprietary formula.

Design choices, for a first-time blender:
* Every ingredient is given in grams, including the alcohol carrier,
  and the amounts add up to a round 50.0 g batch.
* The smallest amount is 0.5 g, so everything can be weighed on an
  ordinary 0.1 g kitchen scale without counting drops.
* Fruit, iris and praline notes use cosmetic-grade fragrance oils,
  which are easy for a beginner to buy and forgiving to dose; the
  floral and base notes use familiar essential oils / absolutes.
* The finished perfume is about 17% fragrance in perfumer's alcohol,
  a normal eau-de-parfum strength, and the steps run in the order a
  beginner would actually work: weigh, mix, macerate, rest, bottle,
  then a single patch-test safety note to finish.
"""

import os
from pathlib import Path

RECIPE = """Kitchen Perfumery: Belle-Inspired, 50g
Original sweet fruity-floral beginner recipe from La Vie Est Belle's public notes only - not its formula. Cosmetic-grade oils:
Top: 1.0g blackcurrant, 1.5g pear
Heart: 1.0g iris (orris), 1.0g jasmine, 0.5g orange blossom (neroli)
Base: 1.5g praline, 1.0g vanilla extract, 0.5g patchouli, 0.5g tonka bean absolute
Carrier: 41.5g perfumer's alcohol (96%); total 50.0g, ~17% fragrance.
1. Clean glass bottle on a 0.1g scale: weigh base, heart, then top, taring between each.
2. Add alcohol, cap, shake 30 seconds until clear.
3. Macerate 14 days in a cool, dark cupboard, shaking gently daily.
4. Rest 2 days; coffee-filter if cloudy, decant to a spray bottle.
Patch test: dab inside elbow, wait 24 hours; skip wearing if redness/itching appears.
"""


def main() -> None:
    """Write the recipe to $OUTPUT_DIR/entry.txt and echo it."""
    output_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    target = output_dir / "entry.txt"
    target.write_text(RECIPE, encoding="utf-8")
    print(RECIPE, end="")
    print(f"[wrote {len(RECIPE)} characters to {target}]")


if __name__ == "__main__":
    main()
