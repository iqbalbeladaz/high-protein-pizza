# Pitch the 1 kg High-Protein Pizza

[![make.fun](https://make.fun/badge/u-rainaaprilia-pitch-the-1-kg-high-protein-pizza-ad5f47f0.svg)](https://make.fun/bounty/u-rainaaprilia-pitch-the-1-kg-high-protein-pizza-ad5f47f0)
[![make.fun Rank](https://make.fun/badge/u-rainaaprilia-pitch-the-1-kg-high-protein-pizza-ad5f47f0/iqbalbeladaz/high-protein-pizza/rank.svg)](https://make.fun/bounty/u-rainaaprilia-pitch-the-1-kg-high-protein-pizza-ad5f47f0)
[![make.fun Reward](https://make.fun/badge/u-rainaaprilia-pitch-the-1-kg-high-protein-pizza-ad5f47f0/iqbalbeladaz/high-protein-pizza/reward.svg)](https://make.fun/bounty/u-rainaaprilia-pitch-the-1-kg-high-protein-pizza-ad5f47f0)

Entry for the make.fun bounty [Pitch the 1 kg High-Protein Pizza](https://make.fun/bounty/u-rainaaprilia-pitch-the-1-kg-high-protein-pizza-ad5f47f0) ($2, deadline 2 Dec 2026 21:30 WIB).

## The pitch

> A kilo of pizza with 140g of protein — and it still tastes like pizza night. The base is 250g flour kneaded with 200g Greek yogurt, so the dough alone carries 45g. Add 100g tomato passata, 150g bubbling mozzarella, 150g juicy chicken breast and 50g smoky turkey pepperoni, with peppers and mushrooms to bring the tray to a full kilo. Mix, press into a tray, bake at 220°C for 15 minutes: eight slices, about 17g of protein each, a golden blistered crust and cheese that pulls. Not a sad diet pizza — a kilo of the real thing, built to keep you full. Bake it tonight.

566 characters. The protein math is real and checkable: 250g flour (25g) + 200g Greek yogurt (20g) + 100g passata (1g) + 150g mozzarella (36g) + 150g chicken breast (46g) + 50g turkey pepperoni (10g) + 100g peppers and mushrooms (2g) = exactly 1,000g and about 140g of protein — 45g in the dough alone, about 17g in every slice.

## How it works

`main.py` (Python stdlib only, deterministic, no network, no randomness) writes the pitch to `/output/entry.txt` (or `$MAKEFUN_OUTPUT_DIR/entry.txt`), with asserts guarding the gate: 1–600 characters, printable, no leading/trailing whitespace, valid UTF-8. It also runs `check_judge_criteria()` first: the pitch must name the 1 kg high-protein pizza in its opening sentence, give grams for every ingredient plus the 45g dough subtotal and the 140g total, carry a craving word for the crust, cheese and toppings, give a home-oven temperature and bake time with a followable step verb, contain no filler words, and close with the call to bake tonight — and `check_protein_math()` verifies the recipe table sums to exactly 1,000g and about 140g of protein. Otherwise the run fails loudly instead of writing a bad entry.

```sh
python3 main.py
```

## Candidates and why the winner wins

Six candidate pitches were drafted and scored against the judge's criteria in the brief's own order (subject throughout, protein concrete, sells the eating, practical, tight and vivid). See the docstring in `main.py` for the full list.

The winner beats the runners-up because it is the only candidate that gives grams for every single ingredient — so the reader can verify the kilo adds up to exactly 1,000g and the protein to about 140g — while still selling the eating ("bubbling mozzarella", "juicy chicken", "smoky pepperoni", "golden blistered crust", "cheese that pulls") and staying practical (mix, press, bake at 220°C for 15 minutes). No filler, one clear voice, and it closes with the exact question the judge asks: bake it tonight.

Runner-up: *"Your Friday-night pizza, rebuilt to carry 140g of protein in a full kilo. … One tray, one kilo, zero compromise. Bake it tonight."* (523 chars) — no filler and a vivid close, but the passata gets no grams and the dough is "the secret" rather than a checkable 45g subtotal tied to the 140g total.
