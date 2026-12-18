#!/usr/bin/env python3
"""Assemble a beginner perfume recipe from a small ingredient table.

The scent brief is an original, kitchen-scale blend that nods to the
publicly listed Black Opium notes: black coffee, vanilla, jasmine,
orange blossom, pear, pink pepper, patchouli and cedar. It is not a
copy of any commercial formula, and the entry text says so plainly.

Why a table instead of one long string? Because the numbers then stay
honest: the same gram values that get printed are the ones summed by
the validator, so the recipe can never claim a total its own parts do
not add up to. If a future tweak changes one line of the table, the
totals, the concentration check and the printed list move together.
"""

import os
from dataclasses import dataclass


@dataclass(frozen=True)
class Ingredient:
    """One weighable line of the formula.

    ``note`` is the scent family a reader should recognise in the
    finished perfume; ``label`` is the shopping-friendly name of the
    material a beginner would actually buy. Keeping both fields lets
    the validator check note coverage without guessing from labels.
    """

    note: str
    label: str
    grams: float


# --- Formula design -------------------------------------------------------
# Batch size first: 30 g total fills a standard 30 ml spray bottle
# roughly (alcohol is lighter than water, so it sits just under the
# shoulder) and is small enough that a failed first attempt wastes
# very little material. That matters for a first perfume.
#
# Strength: 4.50 g of aromatics in 30.00 g total is 15 percent, the
# middle of eau de parfum territory. Weaker would let the coffee fade
# within an hour; stronger would make the patchouli harsh and push
# several absolutes toward their sensible skin limits.
#
# Every amount is a multiple of 0.15 g. A cheap 0.01 g pocket scale
# can hit those targets without chasing the last hundredth, and the
# steps are large enough that one extra drop does not wreck the ratio.
#
# The coffee-vanilla pair is the identity of the scent, so together
# they take 1.95 g, a little over two fifths of the concentrate.
# Vanilla edges ahead of coffee (1.05 g against 0.90 g) because raw
# coffee extract reads bitter and ashy on skin; the vanilla rounds
# that bitterness into something like a sweetened espresso.
#
# In the floral heart, jasmine (0.75 g) deliberately outweighs orange
# blossom (0.45 g). Jasmine gives the creamy white-flower body, while
# orange blossom only needs to lift it with a fresher, greener edge;
# reversing them turns soapy surprisingly fast.
#
# Pear accord at 0.60 g is the opening fruit note. It is dosed above
# the orange blossom because fruity materials flash off in the first
# minutes, so the opening needs extra weight to register at all, yet
# it stays below the jasmine so the perfume never becomes a fruit
# scent with flowers behind it.
#
# Pink pepper is the smallest dose, 0.15 g. Its job is a brief spicy
# sparkle over the pear, nothing more; doubling it makes the top
# smell like a spice rack and it can irritate sensitive skin.
#
# The base is split evenly: patchouli 0.30 g and cedarwood 0.30 g.
# Patchouli is kept restrained because it easily turns muddy and
# swallows vanilla, while an equal weight of dry cedar gives the
# dry-down structure and keeps the sweetness from going flat.
INGREDIENTS = [
    Ingredient("vanilla", "vanilla absolute", 1.05),
    Ingredient("black coffee", "black coffee extract", 0.90),
    Ingredient("jasmine", "jasmine absolute", 0.75),
    Ingredient("pear", "pear accord", 0.60),
    Ingredient("orange blossom", "orange blossom absolute", 0.45),
    Ingredient("patchouli", "patchouli oil", 0.30),
    Ingredient("cedar", "cedarwood oil", 0.30),
    Ingredient("pink pepper", "pink pepper oil", 0.15),
]

# Perfumer's alcohol (high-strength ethanol, ideally denatured for
# fragrance use) is the carrier. 25.50 g brings the batch to exactly
# 30.00 g. Vodka is a poor substitute: its water content clouds
# absolutes and weakens the spray, so the entry names the real thing.
ALCOHOL_GRAMS = 25.50
TARGET_TOTAL_GRAMS = 30.00
TARGET_CONCENTRATION = 0.15  # 15 percent, eau de parfum strength

# The eight notes the brief promises. The validator insists every one
# of them is present in the table, so an editing slip cannot silently
# drop, say, the pear and still ship a "complete" recipe.
REQUIRED_NOTES = {
    "black coffee",
    "vanilla",
    "jasmine",
    "orange blossom",
    "pear",
    "pink pepper",
    "patchouli",
    "cedar",
}


# --- Practical notes for whoever actually makes this ---------------------
# Vanilla absolute and jasmine absolute can be thick, almost syrupy,
# especially in a cold room. Standing the closed bottles in warm
# (not hot) water for a few minutes makes them pour and weigh far
# more accurately; overheating them would drive off the delicate
# top of the jasmine, so lukewarm is the whole trick.
#
# Weigh with the mixing bottle on the scale and tare between each
# addition, adding with a pipette or dropper. Weighing into separate
# dishes first loses a meaningful share of a 0.15 g dose to the dish
# walls, which is exactly the smallest, spiciest ingredient.
#
# Coffee materials vary a lot between suppliers: a CO2 extract tends
# to smell like roasted beans, while some fragrance oils smell like
# sweetened coffee candy. Either works here, but if the candy type
# is used, the vanilla is already partly built in, so expect a
# sweeter result and judge the first batch before changing ratios.
#
# Pear is almost always a synthetic accord rather than a natural
# extract, because real pear yields almost no usable aromatic oil.
# That is normal perfumery practice, not a shortcut to be ashamed of,
# and it is why the label says "accord" instead of "oil".
#
# Use a glass bottle for maceration, not plastic: strong ethanol and
# absolutes can leach plasticisers and pick up off-odours over four
# weeks. A spray top can go on after filtering; during maceration a
# plain tight cap loses less alcohol to evaporation.
#
# What to expect while it rests: in week one the alcohol smell is
# loud and the pear sits apart from everything else. By week two the
# coffee and vanilla start reading as one accord. Weeks three and
# four mostly deepen the base, which is why judging the perfume
# early leads beginners to "fix" problems that time was solving.
#
# If the finished scent is too soapy, the orange blossom is the
# first suspect; if it is muddy, patchouli; if the opening vanishes,
# the pear accord was probably weak. Change one ingredient per batch
# and write the change on the label, otherwise the next batch teaches
# nothing. Scaling the whole table up or down proportionally keeps
# the balance; changing the alcohol alone changes strength, and
# diluting below about 12 percent makes the coffee go thin first.
#
# Do not add water, glycerin or carrier oil to "smooth it out":
# water clouds absolutes, and oils kill the spray pattern and the
# bright opening. Smoothness here comes from maceration, not extras.
#
# Safety deserves the same care as the scent. Absolutes are potent
# and several of these materials are known allergens, so supplier
# safety sheets and IFRA usage limits for leave-on products are the
# authority, not this recipe. Patch test the finished, macerated
# perfume, not the raw oils, and repeat the test if the formula
# changes. Store the bottle away from heat and open flame, since a
# 15 percent perfume in ethanol is flammable, and keep it out of
# reach of children and pets.
def concentrate_grams() -> float:
    """Sum the aromatic materials, excluding the alcohol carrier."""
    return round(sum(item.grams for item in INGREDIENTS), 2)


def ingredient_lines() -> list[str]:
    """Render the weigh-out list, heaviest material first.

    Heaviest-first is also the practical mixing order: the thick
    absolutes go into the bottle while it is empty and easy to swirl,
    and the volatile pink pepper goes in last, spending the least
    time exposed to air before the cap goes on.
    """
    ordered = sorted(INGREDIENTS, key=lambda item: -item.grams)
    return [f"{item.grams:.2f}g {item.label}" for item in ordered]


def build_entry() -> str:
    """Join the recipe sections into the final entry text.

    The wording follows the order a beginner works in: what it is,
    what to weigh, how to mix, how long to wait, what it should smell
    like, and finally the safety notes. Maceration gets four weeks
    total because coffee and patchouli keep changing for weeks; the
    daily shaking in week one helps the absolutes fully dissolve,
    after which leaving the bottle alone lets the blend settle.
    """
    sections = [
        "Midnight Cafe: beginner perfume inspired by Black Opium's "
        "public notes, not the original. Makes ~30g, 15% EDP.",
        "Weigh (0.01g scale) into a clean glass bottle:\n"
        + "\n".join(ingredient_lines())
        + f"\n{ALCOHOL_GRAMS:.2f}g perfumer's alcohol",
        "Method: swirl oils 1 minute, add alcohol, cap, shake 30 "
        "seconds. Label with date and ingredients.",
        "Rest cool and dark: shake daily in week 1, then leave 3 more "
        "weeks (4 weeks maceration total). If cloudy, chill overnight "
        "and coffee-filter into a spray bottle.",
        "Pear/pink pepper open; jasmine/orange blossom heart; long "
        "coffee-vanilla dry-down over patchouli/cedar.",
        "Safety: 24h patch test on inner elbow; skip if red or itchy. "
        "Avoid eyes and broken/irritated skin. Flammable - keep from "
        "flame/heat. Possible allergens (jasmine, orange blossom, "
        "patchouli, cedar, pink pepper, vanilla); check supplier "
        "safety sheets and usage limits.",
    ]
    return "\n".join(sections)


def validate(entry: str) -> None:
    """Refuse to ship a recipe whose numbers or notes do not add up.

    Three independent checks: the platform length gate, the internal
    arithmetic (parts sum to the stated total at the stated
    strength), and note coverage against the brief. Any failure
    raises, so a broken edit fails loudly here instead of producing
    a confident-looking but wrong entry file.
    """
    if not 1 <= len(entry) <= 1000:
        raise ValueError(f"entry is {len(entry)} characters, limit is 1000")

    concentrate = concentrate_grams()
    total = round(concentrate + ALCOHOL_GRAMS, 2)
    if total != TARGET_TOTAL_GRAMS:
        raise ValueError(f"batch totals {total}g, expected {TARGET_TOTAL_GRAMS}g")

    concentration = concentrate / total
    if abs(concentration - TARGET_CONCENTRATION) > 0.001:
        raise ValueError(
            f"concentration {concentration:.1%} is not "
            f"{TARGET_CONCENTRATION:.0%}"
        )

    present = {item.note for item in INGREDIENTS}
    missing = REQUIRED_NOTES - present
    if missing:
        raise ValueError(f"missing required notes: {sorted(missing)}")

    # The printed text must show every material, not just the table:
    # a reader only ever sees the entry, so check what they will read.
    for item in INGREDIENTS:
        if item.label not in entry:
            raise ValueError(f"{item.label} missing from entry text")


def main() -> None:
    entry = build_entry()
    validate(entry)

    # The runner may redirect output through MAKEFUN_OUTPUT_DIR;
    # otherwise the entry lands at the platform's default /output.
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(entry)

    print(
        f"wrote {path}: {len(entry)} characters, "
        f"concentrate {concentrate_grams():.2f}g + "
        f"alcohol {ALCOHOL_GRAMS:.2f}g = {TARGET_TOTAL_GRAMS:.2f}g "
        f"({TARGET_CONCENTRATION:.0%})"
    )


if __name__ == "__main__":
    main()
