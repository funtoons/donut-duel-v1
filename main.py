#!/usr/bin/env python3
"""Donut Duel entry writer.

Writes one complete high-protein donut recipe for 1 kg of flour to
/output/entry.txt. Deterministic, offline, Python standard library only.
"""

import os

ENTRY = (
    "Donut Duel \u2014 Tangzhong Soft Donuts (1 kg high-protein flour)\n"
    "Tangzhong: whisk 60 g flour into 300 ml milk; cook on low 3 min until a thick paste; cool 15 min.\n"
    "Dough: 940 g flour, 11 g instant yeast, 120 g sugar, 15 g salt, 3 eggs (150 g), 200 ml warm milk 35\u00b0C, tangzhong, 80 g soft butter. Knead 12 min until smooth and elastic; windowpane test.\n"
    "Proof 1: cover, 60 min at 28\u00b0C until doubled. Roll 1.5 cm thick, cut 8 cm rings, proof 2: 30 min.\n"
    "Fry: oil 175\u00b0C, 60\u201375 s per side until golden.\n"
    "Toppings: (1) vanilla milk glaze \u2014 150 g icing sugar + 3 tbsp milk + 1 tsp vanilla; (2) chocolate glaze \u2014 150 g dark chocolate + 60 ml cream, dip and sprinkle.\n"
    "Tips: (1) oil at 175\u00b0C \u2014 cooler soaks oil, hotter browns raw centres; (2) don't over-proof: poke test, dough springs back slowly; (3) cool 5 min before glazing so glaze sets, not melts.\n"
)


def main() -> None:
    # Gate: /output/entry.txt must be UTF-8 text of 1 to 1000 characters,
    # not only white space. Fail loudly instead of writing an invalid entry.
    assert 1 <= len(ENTRY) <= 1000, "entry length %d outside 1-1000" % len(ENTRY)
    assert ENTRY.strip(), "entry is only white space"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
