"""Donut Duel entry: writes one complete donut recipe to /output/entry.txt."""

import os

ENTRY = """Brown-Butter Orange Donuts (makes 12)
Dough: 420g bread flour, 50g sugar, 7g instant yeast, 5g salt, 1 tsp cardamom, zest of 1 orange, 180ml milk at 38°C, 2 eggs, 60g melted butter.
1. Mix dry ingredients and zest; add milk, eggs, butter. Rest 10 min; knead 8-10 min until smooth, elastic, slightly tacky.
2. Cover; rise 60-75 min, until doubled.
3. Roll on floured board to 1.5cm thick; cut 8cm rounds, 3cm holes (re-roll scraps once). On floured parchment, cover, proof 30-40 min until puffy; dent springs back slowly.
4. Heat 1L neutral oil in a heavy pot to 175°C (thermometer). Fry 2-3 at a time, 60-90 sec/side, until deep golden, holding 170-180°C. Drain on rack 2 min.
Glaze: brown 40g butter 3-4 min until amber/nutty; cool 5 min. Whisk with 200g icing sugar, 45ml milk, 1 tsp vanilla, 1 tsp orange juice, pinch of salt, until pourable.
5. Dip warm donuts top-down, drip, set glaze-up 10 min. Pillowy, orange-bright, toasty; best within 4 hours.
"""

def main() -> None:
    assert 1 <= len(ENTRY) <= 1000, len(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)

if __name__ == "__main__":
    main()
