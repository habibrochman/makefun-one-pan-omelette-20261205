#!/usr/bin/env python3
"""One Pan, One Perfect Omelette — make.fun bounty entry.

Writes the final recipe text (995 chars, gate 1-1000) to /output/entry.txt.
The sealed scorer reads that file, not stdout.
"""

ENTRY = """SPICY-HONEY OMELETTE — 'nduja, ricotta, thyme (5 min)

For one: 3 eggs (150 g), 1 tbsp water, salt 1/4 tsp, pinch pepper, 15 g butter, 30 g 'nduja (spicy spreadable salami), 2 tbsp ricotta, 1 tsp honey, 1 tsp thyme.

1. Whisk eggs, water, salt, pepper 20 sec, just blended; rest 5 min — salted eggs hold water, stay tender.
2. Butter into a 20 cm pan, medium heat, 45 sec till it foams; swirl.
3. Eggs in. Stir gently 20 sec, then stop; base sets 30 sec.
4. Dot 'nduja on one half, ricotta beside it, honey over both. Fold in thirds, slide onto a heated plate, rest 30 sec.
5. Scatter thyme; cut in: spicy, creamy, golden — honey turns heat warm.

VARIATIONS: (1) Spanish — chorizo for 'nduja, manchego for ricotta, paprika for honey. (2) Dessert — skip 'nduja, thyme; fill with mascarpone, dark chocolate, orange zest.

TIPS: (1) Pull it a beat early — the eggs finish on the plate, never in the pan. (2) Lid on 20 sec: steam sets the top, base never overcooks. (3) Room-temp eggs whisk smooth."""


def validate(text: str) -> None:
    """Gate: /output/entry.txt must be UTF-8, 1-1000 chars, not whitespace-only."""
    if not (1 <= len(text) <= 1000):
        raise ValueError(f"entry length {len(text)} outside gate 1-1000 chars")
    if not text.strip():
        raise ValueError("entry is whitespace-only")


def main() -> None:
    validate(ENTRY)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(f"wrote /output/entry.txt ({len(ENTRY)} chars)")


if __name__ == "__main__":
    main()
