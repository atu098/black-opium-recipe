#!/usr/bin/env python3
"""Write an original Black Opium-inspired perfume recipe entry."""

# Draft notes (authored for this entry):
# - I aimed for a wearable 30g EDP rather than a large batch, so a
#   home maker can test the balance without wasting expensive absolutes.
# - 15% perfume oils (4.5g) gives clear projection while leaving
#   25.5g alcohol, which keeps the coffee-vanilla core from turning syrupy.
# - Vanilla is the largest share because it softens coffee bitterness
#   and anchors the dry-down; coffee is second so the opening still reads dark.
# - Jasmine and orange blossom split the white-floral heart: jasmine adds
#   depth, orange blossom keeps it brighter and less indolic.
# - Pear accord is kept moderate; too much makes the blend feel like candy
#   and hides the florals, too little loses the juicy first impression.
# - Pink pepper is a small sparkle note only, since it can dominate fast.
# - Patchouli and cedarwood ground the base; patchouli slightly higher for
#   earthy warmth, cedar for dry structure so vanilla does not go flat.
# - Maceration is 2-4 weeks because coffee and vanilla need time to merge;
#   daily swirling early helps, hard shaking only adds air and cloudiness.
# - Safety notes are explicit: patch test, flammability, sunlight, and
#   pregnancy/children caution matter for a concentrated home blend.

import os
from pathlib import Path


RECIPE = (
    "Black Opium-inspired EDP, 30g batch at 15% perfume oils "
    "(4.5g oils + 25.5g perfumer's alcohol).\n\n"
    "Oils: coffee absolute 0.70g, vanilla absolute 0.90g, "
    "jasmine absolute 0.55g, orange blossom absolute 0.45g, "
    "pear accord 0.50g, pink pepper EO 0.25g, patchouli EO 0.65g, "
    "cedarwood EO 0.50g. Total oils 4.50g.\n\n"
    "Method: Weigh oils into amber glass, swirl gently until blended. "
    "Add alcohol in three parts, swirling after each; do not shake hard. "
    "Cap, label with date, and rest in a cool dark cupboard. "
    "Macerate 2-4 weeks, swirling once daily for week one, then weekly. "
    "If cloudy, rest another week and decant clear liquid; do not filter "
    "vanilla sediment. Spray lightly: coffee and vanilla "
    "project strongly, while pear and orange blossom lift the opening.\n\n"
    "Safety: Patch test on inner elbow for 24h; stop if irritation. "
    "Flammable: keep away from heat/flame. Avoid eyes, broken skin, and "
    "sunlight on sprayed skin. Not for children; pregnancy/nursing: "
    "consult a clinician. Store upright, cool and dark."
)


def main() -> None:
    text = RECIPE.strip()
    # Gate self-check: entry must be 1-1000 characters.
    assert 1 <= len(text) <= 1000, f"entry length {len(text)} out of range"
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    output_path = output_dir / "entry.txt"
    output_path.write_text(text, encoding="utf-8")
    print(f"wrote {len(text)} chars to {output_path}")


if __name__ == "__main__":
    main()
