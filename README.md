# Vanilla-Bean Tangzhong Donuts — Donut Duel

[![make.fun](https://make.fun/badge/u-rainaaprilia-donut-duel-recipes-go-head-to-head-634fb6f7.svg)](https://make.fun/c/u-rainaaprilia-donut-duel-recipes-go-head-to-head-634fb6f7)
[![rank](https://make.fun/badge/u-rainaaprilia-donut-duel-recipes-go-head-to-head-634fb6f7/didinska21/donut-duel-1212/rank.svg)](https://make.fun/c/u-rainaaprilia-donut-duel-recipes-go-head-to-head-634fb6f7)
[![reward](https://make.fun/badge/u-rainaaprilia-donut-duel-recipes-go-head-to-head-634fb6f7/didinska21/donut-duel-1212/reward.svg)](https://make.fun/c/u-rainaaprilia-donut-duel-recipes-go-head-to-head-634fb6f7)

## Entry

```text
Vanilla-Bean Tangzhong Donuts (10 + holes)
Bread flour 300g (100%), milk 170g, beaten egg 50g, sugar 33g (11%), instant yeast 3.6g (1.2%), salt 5.4g (1.8%), soft butter 30g, vanilla-bean seeds 1g.
Whisk 20g flour + 100g milk over low heat 1-2min to thick paste; cool below 30C. Add remaining flour/milk, egg, sugar, yeast, salt, vanilla; knead 5min. Add butter; knead 8-10min smooth/tacky. Cover; rise at 26C 60-90min until doubled. Dust board with 10g flour; roll 12mm; cut 8cm rings with 2cm holes; reroll once. Cover; proof at 26C 30-45min until puffy with slow spring-back.
Fry 2 at a time in 5cm neutral oil in a deep pot at 175C, 60-75sec/side; holes 30sec/side. First ring: core 94C+. Drain on rack; restore 175C between batches. Cool 5min.
Glazes (5 rings each): brown 25g butter over medium heat 3-4min until nutty with amber flecks; cool 2min, whisk in 80g icing sugar + 15g milk. Chocolate: microwave 50g dark chocolate + 35g cream in 15sec bursts, stirring smooth. Dip tops; rack 15min.
```

Character count: **998** plus one trailing newline = 999 of the 1000-character limit.

## Run

`python3 main.py` writes `/output/entry.txt`.

## Verification

Ran `python3 main.py` locally and compared `/output/entry.txt` byte for byte
against the recipe above plus one trailing newline: 999 bytes total, inside
the 1000-character limit. The program is deterministic, uses only the Python
standard library, and touches no network.

## Why this recipe

Tangzhong keeps the crumb pillowy for a day; every amount is in grams with
baker's percentages, proofing ends on a slow spring-back cue, frying holds
175C with oil restored between batches, and the first ring is checked to a
94C core. Two glazes — brown butter and dark chocolate — are specified with
the same precision as the dough.
