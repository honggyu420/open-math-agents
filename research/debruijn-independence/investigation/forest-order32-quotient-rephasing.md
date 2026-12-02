# Changing the descent-mask solution at order 32

The simple binary de Bruijn graph of order 32 has an independent set of **2,082,407,564** words. The corresponding loop-retained set has **2,082,407,563** words. The necklace upper bounds are 2,082,408,355 and 2,082,408,354, leaving a gap of **791** in each convention.

The [rephased certificate](forest-order32-rephased-delta.bin.gz) gains **5,006** words over the archived size 2,082,402,558 in the simple graph. It specifies 1,801,284 additions and 1,796,278 removals in both conventions. It uses the same encoding and archive as the [separate +3,597 migration certificate](forest-order32-defect-migration.md), exceeding that construction by 1,409 words. The two earlier certificates keep their own filenames.

## A change that preserves every descent-mask maximum

The archived descent rule assigns a membership bit to each nonempty visible linear descent mask. On every circular descent mask of primitive period $p$ with at least two marks, the rule gives an independent rotation trace of size $(p-1)/2$. One can choose another such rule before repairing individual binary lifts.

An [explicit list of 190 visible masks](forest-order32-quotient-trade.txt) specifies which assignment bits to reverse in the original order-32 rule. Exactly **142 circular mask classes** see any of these changes. Each retains an independent trace meeting its own bound. The change removes 407,136 binary words and adds 407,136 others. To check completeness, extend each changed visible mask with its two hidden adjacent bonds. At most one hidden bond can carry a descent, so the three possible completions enumerate every affected circle up to rotation. The [trade checker](check_forest_order32_quotient_trade.py) verifies them and counts the physical words by a two-state recurrence on their consecutive bits.

On this alternative background, a 709-word repair of a binary lift of the repeated $(4,7)$ mask gave one additional selected word. Transporting its additions to other lifts with the same aligned descents and checking their actual neighbors by matching gained 470 words on a compatible intermediate set. Rephasing a second quotient family allowed all 572 previously deficient $(2,5,4)$ lifts to become sharp. Further independent candidates used other quotient phases and were combined by matching on their symmetric differences. These construction choices are independent of the verification of the final bitmap.

## Replay

From the repository root run

```sh
python3 investigation/check_forest_order32_quotient_trade.py
python3 investigation/check_forest_order32_delta.py investigation/forest-order32-rephased-delta.bin.gz
python3 investigation/check_forest_order32_defects.py investigation/forest-order32-rephased-delta.bin.gz
```

The [membership replay](check_forest_order32_delta.py) reconstructs both independent sets and checks every shift incident to an added word. The [circle audit](check_forest_order32_defects.py) compares directly counted shortages with the global loss of 1,582 incidences. Every deficient circle is one short. Exactly 1,465 have a repeated descent mask and 117 have a primitive descent mask. All other circles meet their bounds.
