#!/usr/bin/env python3
"""Write one short iced matcha latte recipe, measured entirely in grams.

The recipe is assembled from weighed parts so the gram amounts stay easy to
audit: every ingredient carries its mass, the whisking water is split into a
paste stage and a frothing stage, and a small self-check guards the entry
gate (1-500 characters, not blank) plus the required recipe elements.
"""

import os
import sys

# (ingredient, grams) -- one iced matcha latte, about a 350 ml glass once
# the ice starts to melt.
INGREDIENTS = (
    ("ceremonial matcha", 3),
    ("water", 60),
    ("cold milk", 170),
    ("honey", 12),
    ("ice", 120),
)

PASTE_WATER_G = 20  # first whisking stage; the rest froths the matcha


def ingredient_line() -> str:
    return ", ".join(f"{grams}g {name}" for name, grams in INGREDIENTS) + "."


def build_entry() -> str:
    total_water = dict((name, grams) for name, grams in INGREDIENTS)["water"]
    rest_water = total_water - PASTE_WATER_G
    lines = [
        "Iced Matcha Latte (1 glass)",
        ingredient_line(),
        (
            f"1. Sift matcha into a bowl. Whisk with {PASTE_WATER_G}g water "
            f"into a smooth paste, add the remaining {rest_water}g, and "
            "whisk in an M shape for 20 seconds until frothy."
        ),
        "2. Whisk in the honey until dissolved.",
        (
            "3. Put ice in a glass, pour in milk, then slowly pour matcha "
            "over the ice to layer. Stir before drinking."
        ),
        "Tip: keep the water at 75\u00b0C; hotter water makes matcha bitter and dulls its colour.",
    ]
    assert PASTE_WATER_G + rest_water == total_water
    return "\n".join(lines)


def self_check(text: str) -> None:
    """Gate checks plus the elements the recipe must contain."""
    if not text.strip():
        raise ValueError("entry is blank")
    if not 1 <= len(text) <= 500:
        raise ValueError(f"entry is {len(text)} characters, gate is 1-500")
    lowered = text.lower()
    for required in ("matcha", "water", "milk", "honey", "whisk", "layer", "tip:"):
        if required not in lowered:
            raise ValueError(f"entry is missing {required!r}")
    if lowered.count("tip:") != 1:
        raise ValueError("entry must carry exactly one tip")
    for _name, grams in INGREDIENTS:
        if f"{grams}g" not in text:
            raise ValueError(f"missing gram amount {grams}g")


def main(argv: list[str]) -> int:
    destination = argv[1] if len(argv) > 1 else "/output/entry.txt"
    text = build_entry()
    self_check(text)
    folder = os.path.dirname(os.path.abspath(destination))
    os.makedirs(folder, exist_ok=True)
    with open(destination, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(text)
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
