# A sharp 127-word repair bound at order 32

For the 33-site binary circle represented by **122153213** in reading order, the minimum number of changes required to raise its contribution from 15 to 16 while preserving or increasing every other circle count is **exactly 127**. The starting set is the previously certified simple order-32 independent set of 2,082,402,558 words. A minimum repair adds 64 words and removes 63. This determines the shortest repair for this target and starting set. [Starting set](descent-repairs.md) · [Boundary expansion and disjoint obstructions](forest-boundary-core-expansion.md)

## An additive integer lower bound

The proof applies to every even order. Choose a finite family of circles. Each word appearing in that family belongs to one or two of its circles. Assign its unit cost of changing membership to its first incident circle in a fixed order. For a word on two circles one may subtract any integer price from its first coefficient and add that price to its second coefficient. The sum of the coefficients at each word stays one.

On each circle, enumerate every independent trace satisfying its required minimum cardinality. For each trace, add the local coefficients of the windows where it differs from the starting trace. Take the minimum of these costs on the circle and then sum the minima over the family.

Every global repair restricts to an allowed trace on every circle. Summing its local costs counts every changed word appearing in the family exactly once. Thus the sum of the circle minima is a lower bound on the total number of changes, including when some individual coefficients are negative.

For the target above, 329 nonzero integer prices on 316 circles give a sum of minima of 127. They were found by solving a linear relaxation of the local trace conditions. The [certificate](forest-order32-exact-support.json.gz) contains only the integer prices and the 127 words of the upper witness. The [independent checker](check_forest_exact_support.py) calculates every local minimum by enumerating permitted traces in integer arithmetic. It then checks the four shifts of every added word and verifies the old and new counts on every circle touched by the repair.

```sh
python3 investigation/check_forest_exact_support.py
```
