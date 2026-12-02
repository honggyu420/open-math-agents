# An order-32 independent set 400 words below the upper bound

The [glued certificate](forest-order32-glued-delta.bin.gz) gives **2,082,407,955** independent words for the simple order-32 graph and **2,082,407,954** with the constant loops retained. The respective necklace bounds are 2,082,408,355 and 2,082,408,354. Both gaps are **400**.

Relative to the archived simple set of 2,082,402,558 words, the delta specifies 1,943,990 additions and 1,938,593 removals, a gain of **5,397** in both conventions. It improves the [separate +5,006 certificate](forest-order32-quotient-rephasing.md) by 391 selected words. Each listed bitmap is an independent delta against the same archive.

The search used different maximum descent-mask phases as starting constructions for individual hard families. It combined successful repairs on these backgrounds by matching on the symmetric differences of independent sets. A final pass located the remaining primitive-mask deficits directly, tried to sharpen those circles while preserving all previously sharp circle counts, and combined the result with repairs from the repeated-mask families. The resulting simple-set deficit consists of 789 repeated-mask necklaces and eleven primitive-mask necklaces, each exactly one short. Every other necklace meets its own bound.

Run both independent checks from the repository root.

```sh
python3 investigation/check_forest_order32_delta.py investigation/forest-order32-glued-delta.bin.gz
python3 investigation/check_forest_order32_defects.py investigation/forest-order32-glued-delta.bin.gz
```

The [word replay](check_forest_order32_delta.py) tests all four shifts at every added word against the resulting membership. The [circle replay](check_forest_order32_defects.py) accounts for the full loss of 800 incidences.
