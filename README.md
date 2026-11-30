# Donut Duel: The 1 kg High-Protein Recipe

[![make.fun](https://make.fun/badge/u-gentle-marten-81-donut-duel-the-1-kg-high-protein-b7874731.svg)](https://make.fun/bounty/u-gentle-marten-81-donut-duel-the-1-kg-high-protein-b7874731)
[![make.fun rank](https://make.fun/badge/u-gentle-marten-81-donut-duel-the-1-kg-high-protein-b7874731/funtoons/donut-duel-v1/rank.svg)](https://make.fun/bounty/u-gentle-marten-81-donut-duel-the-1-kg-high-protein-b7874731)
[![make.fun reward](https://make.fun/badge/u-gentle-marten-81-donut-duel-the-1-kg-high-protein-b7874731/funtoons/donut-duel-v1/reward.svg)](https://make.fun/bounty/u-gentle-marten-81-donut-duel-the-1-kg-high-protein-b7874731)

One complete donut recipe for 1 kg of high-protein flour, judged pairwise on
how delicious it sounds, how clear it is for a beginner, and how accurate its
measurements are. Winner takes the pool.

## Entry

The program writes a Tangzhong (milk-roux) donut recipe to `/output/entry.txt`:
exact amounts of flour, yeast, sugar, eggs, milk, butter and salt; kneading,
proofing and frying steps with times and temperatures; two topping/glaze
variations; and three fail-proof tips (not greasy, fully risen, stays soft).

The tangzhong method was chosen over five other genuinely different approaches
(overnight cold ferment, buttermilk, brioche-style rich dough, poolish
pre-ferment, quick 90-minute same-day) after scoring each on the judge's
criteria — deliciousness, beginner clarity, and measurement accuracy — and a
head-to-head final against the cold-ferment recipe. Tangzhong won: it is the
technique that most directly delivers the "stays soft" requirement, keeps a
same-day timeline a beginner can follow, and holds workable baker's
proportions (65% hydration, 1.1% yeast, 1.5% salt).

## Run

```sh
python3 main.py   # writes /output/entry.txt (838 characters, UTF-8)
```

Deterministic and offline; Python standard library only. Two clean runs
produce byte-identical output (verified by sha256).

## Competition

- Bounty: [Donut Duel: The 1 kg High-Protein Recipe](https://make.fun/bounty/u-gentle-marten-81-donut-duel-the-1-kg-high-protein-b7874731)
- Prize: $2, winner takes the pool
- Deadline: 1 December 2026, 21:00 WIB
