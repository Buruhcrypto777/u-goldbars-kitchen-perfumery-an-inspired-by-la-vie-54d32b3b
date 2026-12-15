# Kitchen Perfumery: Belle-Inspired

A tiny pure-stdlib Python program that writes one short DIY perfume
recipe for beginners: an original sweet fruity-floral blend inspired
by La Vie Est Belle and built only from its public notes
(blackcurrant and pear; iris, jasmine and orange blossom; praline,
vanilla, patchouli and tonka bean). It is an inspired-by kitchen
recipe, not the proprietary formula.

Every ingredient, including the perfumer's-alcohol carrier, is given
in grams and adds up to a 50.0 g batch (about 17% fragrance), with
nothing smaller than 0.5 g so it can all be weighed on a 0.1 g
kitchen scale. Numbered steps cover weighing, mixing, a 14-day
maceration, resting and bottling, and the recipe ends with a single
patch-test safety note.

## Run

```sh
python3 main.py
```

This writes the recipe to `$OUTPUT_DIR/entry.txt` (default
`/output/entry.txt`), creating the directory if needed, and prints
it to the terminal. Set `OUTPUT_DIR` to write somewhere else:

```sh
OUTPUT_DIR=/tmp/out python3 main.py
```

The output is 783 characters of UTF-8 text, identical on every run.

[![make.fun](https://make.fun/badge/u-goldbars-kitchen-perfumery-an-inspired-by-la-vie-54d32b3b.svg)](https://make.fun/bounty/u-goldbars-kitchen-perfumery-an-inspired-by-la-vie-54d32b3b?utm_source=github&utm_medium=readme)
[![rank](https://make.fun/badge/u-goldbars-kitchen-perfumery-an-inspired-by-la-vie-54d32b3b/Buruhcrypto777/u-goldbars-kitchen-perfumery-an-inspired-by-la-vie-54d32b3b/rank.svg)](https://make.fun/bounty/u-goldbars-kitchen-perfumery-an-inspired-by-la-vie-54d32b3b?utm_source=github&utm_medium=readme)
[![reward](https://make.fun/badge/u-goldbars-kitchen-perfumery-an-inspired-by-la-vie-54d32b3b/Buruhcrypto777/u-goldbars-kitchen-perfumery-an-inspired-by-la-vie-54d32b3b/reward.svg)](https://make.fun/bounty/u-goldbars-kitchen-perfumery-an-inspired-by-la-vie-54d32b3b?utm_source=github&utm_medium=readme)
