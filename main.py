"""Kitchen Candle entry: writes the inspired-by Mahogany Teakwood recipe.

Standard library only. The recipe is an original blend built from the
public notes (rich mahogany, black teakwood, dark oak, frosted lavender).
Amounts: 170 g coconut-soy wax, 13.6 g fragrance oils (8% load, split
5.4/4.1/2.7/1.4 g across the four notes), one CD-12 wick for a ~7 cm jar.
"""

import os

ENTRY = """Frost on Dark Wood — original inspired-by Mahogany Teakwood (public notes only, not the proprietary formula)

One 220 ml heatproof jar, ~7 cm across:
- 170 g coconut-soy wax
- 13.6 g fragrance oils (8% of wax): 5.4 g rich mahogany, 4.1 g black teakwood, 2.7 g dark oak, 1.4 g frosted lavender
- 1 CD-12 cotton wick with tab

Mahogany leads, teakwood adds dry smoke, oak is the dark floor; lavender is cold frost on top, never soap.

1. Stick wick dead-centre; hold straight with a clothespin. Weigh everything in grams.
2. Melt wax in a jug in a water bath to 75°C, stirring occasionally — never direct flame.
3. Off heat, cool to 65°C, add fragrance, stir slowly 2 minutes so it binds, not pools.
4. Pour at 55–60°C in one slow stream, leaving 1 cm headspace. Tap once to lift bubbles.
5. Cool undisturbed 24 hours, trim wick to 5 mm, cure 7 days: woods deepen, lavender settles.

Burn safety: first burn until melt pool reaches the edge (~2 hours); never over 4 hours or unattended.
"""


def main() -> None:
    assert 1 <= len(ENTRY) <= 1000, len(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
