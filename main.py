"""Kitchen Perfumery entry: an original Bleu-inspired woody-citrus Eau de Parfum.

Blend design (20.0 g total at 20% EdP concentrate):
- Base (2.1 g / 52.5% of oils): cedarwood (1.1 g) gives a dry woody spine,
  sandalwood (0.8 g) softens the edges, and incense (0.2 g) adds subtle smoke
  without overwhelming the blend.
- Heart (0.6 g / 15.0% of oils): ginger bridges fresh top notes to warm woods.
- Top (1.3 g / 32.5% of oils): grapefruit (0.8 g) leads over lemon (0.4 g),
  lifted by a sparing 0.1 g of mint so cooling freshness never turns toothpaste-like.
- Carrier (16.0 g): 95% neutral ethanol (perfumer's alcohol), every weight
  measurable to 0.1 g on a standard kitchen scale.
"""

from decimal import Decimal
import os
from pathlib import Path

REQUIRED_NOTES = (
    "lemon",
    "grapefruit",
    "mint",
    "ginger",
    "cedarwood",
    "sandalwood",
    "incense",
)

CEDARWOOD_G = Decimal("1.1")
SANDALWOOD_G = Decimal("0.8")
INCENSE_G = Decimal("0.2")
GINGER_G = Decimal("0.6")
GRAPEFRUIT_G = Decimal("0.8")
LEMON_G = Decimal("0.4")
MINT_G = Decimal("0.1")
CARRIER_G = Decimal("16.0")

BASE_G = CEDARWOOD_G + SANDALWOOD_G + INCENSE_G
HEART_G = GINGER_G
TOP_G = GRAPEFRUIT_G + LEMON_G + MINT_G
OILS_G = BASE_G + HEART_G + TOP_G
STATED_TOTAL_G = Decimal("20.0")
SCALE_STEP = Decimal("0.1")

RECIPE_TEXT = (
    f"Azure Woods EdP (Bleu-inspired; {STATED_TOTAL_G} g total, 20% concentrate)\n\n"
    f"Blend ({OILS_G} g oils + {CARRIER_G} g carrier = {STATED_TOTAL_G} g):\n"
    f"- Base ({BASE_G} g): cedarwood {CEDARWOOD_G} g, sandalwood {SANDALWOOD_G} g, incense {INCENSE_G} g\n"
    f"- Heart ({HEART_G} g): ginger {GINGER_G} g\n"
    f"- Top ({TOP_G} g): grapefruit {GRAPEFRUIT_G} g, lemon {LEMON_G} g, mint {MINT_G} g\n"
    f"- Carrier: {CARRIER_G} g perfumer's alcohol (95% neutral ethanol)\n\n"
    "Method:\n"
    "1. On a 0.1 g scale, weigh base oils into a tared glass bottle, then ginger, then citrus and mint; swirl to marry.\n"
    f"2. Add {CARRIER_G} g alcohol, cap tightly, and swirl 30 seconds.\n"
    "3. Macerate 21 days in a cool, dark place, shaking gently every 3 days.\n"
    "4. Rest chilled 24 hours, then strain through a coffee filter into an amber atomizer.\n\n"
    "Safety: Patch-test 1 drop on clean inner forearm and wait 24 hours for irritation before full wear; avoid eyes and broken skin."
)


def validate_recipe(text: str) -> None:
    """Verify character bounds, required notes, 0.1 g measurability, and gram sum."""
    if not (1 <= len(text) <= 800):
        raise ValueError(f"Recipe length {len(text)} is outside 1-800 characters.")

    lowered = text.lower()
    missing = [note for note in REQUIRED_NOTES if note not in lowered]
    if missing:
        raise ValueError(f"Missing required notes: {', '.join(missing)}")

    note_weights = {
        "cedarwood": CEDARWOOD_G,
        "sandalwood": SANDALWOOD_G,
        "incense": INCENSE_G,
        "ginger": GINGER_G,
        "grapefruit": GRAPEFRUIT_G,
        "lemon": LEMON_G,
        "mint": MINT_G,
    }
    for note, weight in note_weights.items():
        if f"{note} {weight} g" not in lowered:
            raise ValueError(f"Missing or mismatched weight for {note}: {weight} g.")

    weights = (*note_weights.values(), CARRIER_G)
    for weight in weights:
        if weight <= 0 or weight % SCALE_STEP != 0:
            raise ValueError(f"Weight {weight} g is not a positive 0.1 g increment.")

    computed_total = sum(weights)
    if computed_total != STATED_TOTAL_G:
        raise ValueError(
            f"Ingredient sum {computed_total} g != stated total {STATED_TOTAL_G} g."
        )
    if f"{STATED_TOTAL_G} g" not in text or f"{CARRIER_G} g" not in text:
        raise ValueError("Stated total or carrier gram amount missing from recipe text.")


def main() -> None:
    """Validate and write the recipe entry to MAKEFUN_OUTPUT_DIR/entry.txt."""
    validate_recipe(RECIPE_TEXT)
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(RECIPE_TEXT, encoding="utf-8")


if __name__ == "__main__":
    main()
