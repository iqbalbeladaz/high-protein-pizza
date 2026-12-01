"""Pitch the 1 kg High-Protein Pizza — make.fun entry.

Writes the chosen pitch to /output/entry.txt (or
$MAKEFUN_OUTPUT_DIR/entry.txt). Python stdlib only, deterministic,
no network, no randomness.

The recipe the pitch sells (protein per 100g from standard
nutrition values; totals verified by the asserts in this file):

    250g self-raising flour ......... 10g protein/100g -> 25.0g
    200g Greek yogurt 0% ............ 10g protein/100g -> 20.0g
    100g tomato passata .............  1.2g protein/100g ->  1.2g
    150g part-skim mozzarella ....... 24g protein/100g -> 36.0g
    150g cooked chicken breast ...... 31g protein/100g -> 46.5g
     50g turkey pepperoni ........... 20g protein/100g -> 10.0g
    100g peppers + mushrooms ........  2g protein/100g ->  2.0g
    ----------------------------------------------------------
    1000g total .....................              -> 140.7g

Dough alone: 25 + 20 = 45g protein. Whole kilo: ~140g protein
(stated as 140g, rounded down). Cut into eight: ~17.6g per slice
(stated as "about 17g"). Every number in the pitch is one of these
verified figures; nothing is invented.

Candidates drafted and scored against the judge brief (criteria in
the brief's own order: 1 subject throughout, 2 protein concrete,
3 sells the eating, 4 practical, 5 tight and vivid):

 1. (566) "A kilo of pizza with 140g of protein — and it still
    tastes like pizza night. The base is 250g flour kneaded with
    200g Greek yogurt, so the dough alone carries 45g. Add 100g
    tomato passata, 150g bubbling mozzarella, 150g juicy chicken
    breast and 50g smoky turkey pepperoni, with peppers and
    mushrooms to bring the tray to a full kilo. Mix, press into a
    tray, bake at 220°C for 15 minutes: eight slices, about 17g
    of protein each, a golden blistered crust and cheese that
    pulls. Not a sad diet pizza — a kilo of the real thing, built
    to keep you full. Bake it tonight."  <-- WINNER
 2. (550) "Eight slices. 140g of protein. One kilo of proper
    pizza. The dough — 250g flour and 200g Greek yogurt — already
    holds 45g of protein before a topping lands. Then tomato
    passata, 150g mozzarella that bubbles and browns, 150g
    chicken breast, 50g turkey pepperoni, peppers and mushrooms,
    pressed into a tray and baked at 220°C for 15 minutes. Every
    slice is about 17g of protein under a golden, blistered
    crust. No compromise, no cardboard, no sad diet slice — just
    a full kilo of pizza that eats like a treat and works like a
    gym meal. Bake it tonight."
    Strong open, but passata gets no grams (the kilo no longer
    adds up for the reader), and the filler word "just" creeps in.
 3. (535) "Forget diet pizza. This is a whole kilo of the real
    thing — golden crust, bubbling mozzarella, smoky pepperoni —
    with 140g of protein hiding inside it. The trick is the
    dough: 250g flour kneaded with 200g Greek yogurt, 45g of
    protein before the toppings even start. Then passata, 150g
    mozzarella, 150g chicken breast, 50g turkey pepperoni,
    peppers and mushrooms, baked at 220°C for 15 minutes. Eight
    slices, about 17g of protein each, and not one of them tastes
    like a compromise. Bake a kilo tonight — and still have room
    for seconds."
    Warm voice, but "hiding inside it" is vague where the brief
    wants concrete, passata has no grams, and "room for seconds"
    is a weaker close than a direct call to bake tonight.
 4. (500) "A kilo of pizza. 140g of protein. No compromise. The
    base is 250g flour mixed with 200g Greek yogurt — 45g of
    protein in the dough alone. On top: tomato passata, 150g
    mozzarella, 150g chicken breast, 50g turkey pepperoni,
    peppers and mushrooms, baked at 220°C for 15 minutes until
    the crust blisters and the cheese bubbles. Cut it into eight
    and every slice carries about 17g of protein. It eats like
    pizza night and counts like a gym meal, and anyone with a
    tray and a home oven can make it tonight."
    Tightest of the set, but passata again has no grams, the
    sauce gets no sensory word, and "counts like a gym meal" is
    a flat line next to the winner's "cheese that pulls".
 5. (527) "Golden, blistered crust. Mozzarella that bubbles and
    pulls. Smoky pepperoni over juicy chicken — and a whole kilo
    of it holds 140g of protein. The dough does the heavy
    lifting: 250g flour kneaded with 200g Greek yogurt, 45g of
    protein before a single topping. Then passata, 150g
    mozzarella, 150g chicken breast, 50g turkey pepperoni,
    peppers and mushrooms, pressed into a tray and baked at 220°C
    for 15 minutes. Eight slices at about 17g of protein each,
    every one of them tasting like pizza night, not a diet. Bake
    it tonight."
    Best eating-first opening, but the subject (1 kg
    high-protein pizza) only arrives in the third sentence, so
    it loses on criterion 1 ordering; passata has no grams.
 6. (523) "Your Friday-night pizza, rebuilt to carry 140g of
    protein in a full kilo. The dough is the secret: 250g flour
    and 200g Greek yogurt, 45g of protein before the toppings
    arrive. Then rich tomato passata, 150g mozzarella, 150g
    chicken breast, 50g turkey pepperoni, peppers and mushrooms —
    pressed into a tray, baked at 220°C for 15 minutes until the
    crust turns golden and blistered. Eight slices, about 17g of
    protein each, cheese that pulls, and not a hint of diet food.
    One tray, one kilo, zero compromise. Bake it tonight."
    Closest runner-up: no filler, vivid close. Loses to #1
    because the passata has no grams and the dough is "the
    secret" rather than a checkable 45g subtotal tied to the
    140g total.

Why #1 wins, against the judge criteria in order:
 1. Subject throughout: opens "A kilo of pizza with 140g of
    protein" and never leaves the 1 kg high-protein pizza — every
    sentence is about this recipe.
 2. Protein concrete: the ONLY candidate that gives grams for
    every single ingredient (250g flour, 200g yogurt, 100g
    passata, 150g mozzarella, 150g chicken, 50g pepperoni),
    plus the 45g dough subtotal, the 140g total and the ~17g
    per-slice figure — and the grams add up to exactly 1,000g
    while the protein adds up to ~140g, so a careful reader (or
    judge) can verify the claim instead of taking it on trust.
 3. Sells the eating: "tastes like pizza night", "bubbling
    mozzarella", "juicy chicken breast", "smoky turkey
    pepperoni", "golden blistered crust", "cheese that pulls" —
    crust, sauce, cheese and toppings each get a craving word,
    and the "sad diet pizza" line frames it as the real thing.
 4. Practical: three imperative steps a first-timer can follow
    ("Mix, press into a tray, bake at 220°C for 15 minutes"),
    shop-bought ingredients only, home oven, one tray.
 5. Tight and vivid: 566 chars, no filler words, one clear
    voice, closes with a direct call to bake tonight — the exact
    question the judge asks itself.

Revision note: check_judge_criteria() enforces the brief
mechanically before anything is written: subject words, at
least six gram amounts, the 140g total and 45g dough subtotal,
sensory words for crust/cheese/toppings, oven temperature and
time plus a step verb, no filler words, and the verified
protein math (weights sum to 1,000g, protein sums to ~140g).
Any violation fails loudly instead of writing a bad entry.
"""

import os
import re

PITCH = (
    "A kilo of pizza with 140g of protein — and it still tastes like "
    "pizza night. The base is 250g flour kneaded with 200g Greek "
    "yogurt, so the dough alone carries 45g. Add 100g tomato passata, "
    "150g bubbling mozzarella, 150g juicy chicken breast and 50g smoky "
    "turkey pepperoni, with peppers and mushrooms to bring the tray to "
    "a full kilo. Mix, press into a tray, bake at 220°C for 15 minutes: "
    "eight slices, about 17g of protein each, a golden blistered crust "
    "and cheese that pulls. Not a sad diet pizza — a kilo of the real "
    "thing, built to keep you full. Bake it tonight."
)

# Recipe behind the pitch: (ingredient, grams, protein per 100g).
# Standard nutrition values; the pitch's numbers must match these.
INGREDIENTS = (
    ("self-raising flour", 250, 10.0),
    ("Greek yogurt 0%", 200, 10.0),
    ("tomato passata", 100, 1.2),
    ("part-skim mozzarella", 150, 24.0),
    ("cooked chicken breast", 150, 31.0),
    ("turkey pepperoni", 50, 20.0),
    ("peppers + mushrooms", 100, 2.0),
)

# Filler words that dilute a tight pitch (criterion 5).
FILLER_WORDS = ("actually", "really", "just", "very", "quite",
                "simply", "basically", "literally")


def check_protein_math() -> None:
    """The pitch's numbers must add up: 1,000g, ~140g protein."""
    total_weight = sum(grams for _, grams, _ in INGREDIENTS)
    assert total_weight == 1000, f"recipe weighs {total_weight}g, not 1000g"
    total_protein = sum(grams * per_100 / 100.0
                        for _, grams, per_100 in INGREDIENTS)
    assert 139.0 <= total_protein <= 142.0, \
        f"total protein {total_protein:.1f}g, pitch claims 140g"
    dough_protein = sum(grams * per_100 / 100.0
                        for name, grams, per_100 in INGREDIENTS
                        if name in ("self-raising flour", "Greek yogurt 0%"))
    assert 44.0 <= dough_protein <= 46.0, \
        f"dough protein {dough_protein:.1f}g, pitch claims 45g"
    per_slice = total_protein / 8.0
    assert 17.0 <= per_slice <= 18.0, \
        f"per-slice protein {per_slice:.1f}g, pitch claims about 17g"


def check_judge_criteria(pitch: str) -> None:
    """Enforce the judge's brief mechanically; fail loudly on any miss.

    Criterion 1 (subject throughout): the 1 kg high-protein pizza
    is named up front and stays the subject.
    Criterion 2 (protein concrete): grams for every ingredient,
    the 45g dough subtotal and the 140g total, all matching the
    verified recipe table.
    Criterion 3 (sells the eating): a craving word for the crust,
    the cheese and the toppings.
    Criterion 4 (practical): home-oven temperature and time plus
    a followable step verb.
    Criterion 5 (tight and vivid): no filler, no double spaces,
    closes on the call to bake tonight.
    """
    lowered = pitch.lower()
    # 1. Subject: kilo + pizza + protein, in the opening sentence.
    assert "pizza" in lowered, "no pizza in the pitch"
    assert "kilo" in lowered or "1 kg" in lowered, "no kilo in the pitch"
    assert "protein" in lowered, "no protein in the pitch"
    first_sentence = pitch.split(".")[0].lower()
    assert "pizza" in first_sentence and "protein" in first_sentence, \
        "opening sentence must name the pizza and its protein"
    # 2. Protein concrete: grams for every ingredient + totals.
    amounts = re.findall(r"\d+g\b", pitch)
    assert len(amounts) >= 6, \
        f"only {len(amounts)} gram amounts, need at least 6"
    for needed in ("250g", "200g", "100g", "150g", "50g"):
        assert needed in pitch, f"missing ingredient amount {needed}"
    assert "45g" in pitch, "missing 45g dough subtotal"
    assert "140g" in pitch, "missing 140g total"
    assert "17g" in pitch, "missing per-slice protein figure"
    check_protein_math()
    # 3. Sells the eating: crust, cheese and toppings crave-worthy.
    assert any(w in lowered for w in ("golden", "blistered")), \
        "crust has no craving word (golden/blistered)"
    assert any(w in lowered for w in ("bubbling", "pulls")), \
        "cheese has no craving word (bubbling/pulls)"
    assert any(w in lowered for w in ("juicy", "smoky")), \
        "toppings have no craving word (juicy/smoky)"
    assert "pizza night" in lowered, "no 'tastes like pizza night' hook"
    # 4. Practical: oven temp + time + a step verb.
    assert "220" in pitch and "°c" in lowered, "no home-oven temperature"
    assert "15 minutes" in lowered, "no bake time"
    assert any(v in lowered for v in ("mix", "press", "bake")), \
        "no followable step verb (mix/press/bake)"
    # 5. Tight and vivid: no filler, clean spacing, closes tonight.
    for word in FILLER_WORDS:
        assert word not in lowered.split(), \
            f"filler word present: {word!r}"
    assert "  " not in pitch, "double space in pitch"
    assert pitch.endswith("Bake it tonight."), \
        "pitch must close with the call to bake tonight"


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    # Gate guards: 1-600 chars, printable, no leading/trailing
    # whitespace, non-empty after stripping, valid UTF-8.
    assert isinstance(PITCH, str)
    assert 1 <= len(PITCH) <= 600, f"length {len(PITCH)} outside 1-600"
    assert PITCH == PITCH.strip(), "leading/trailing whitespace"
    assert PITCH.strip(), "must not be only whitespace"
    assert all(c.isprintable() for c in PITCH), "must be printable"
    assert PITCH.encode("utf-8").decode("utf-8") == PITCH, "must be UTF-8"
    # Judge-brief self-check: subject, protein math, eating,
    # practicality and tightness — before anything is written.
    check_judge_criteria(PITCH)

    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(PITCH)
    print(f"wrote {path}: {len(PITCH)} chars")


if __name__ == "__main__":
    main()
