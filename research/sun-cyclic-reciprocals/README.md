# Cyclic reciprocal sums modulo a prime square

Given a prime p ≥ 11, choose any target modulo p² and any ordered pair of distinct entries from 1 through p − 1. There is a permutation of those integers ending in the chosen pair whose cyclic sum of reciprocal products equals the target modulo p². The cutoff is sharp.

The [four-page proof](cyclic-reciprocal-sums.pdf) gives an explicit construction for every prime p ≥ 283 and exact finite certificates for the 56 smaller primes starting at 11. For large primes it gives at least (p − 3 − 12⌈log₂ p⌉)! witnesses for each target and terminal pair.

## Reproduce the finite calculation

Use Python 3.9 or later. The first command builds a witness at p = 11 with target 42 and final entries 7, 3. The second verifies all targets and all terminal pairs for the entire finite range. The third recomputes edge sums independently for recovered witnesses, including all 10,890 choices at p = 11.

```sh
python3 construct.py 11 42 --ends 7 3
python3 construct.py --check-finite
python3 test_construct.py
```

An independent C++17 verifier enumerates absolute path costs and tracks reachable residues in Boolean arrays. It uses different arithmetic from the Python bitset implementation.

```sh
c++ -O2 -std=c++17 anyends_audit.cpp -o /tmp/sun-verify-finite
/tmp/sun-verify-finite
```

## Lean verification

Zhi-Wei Sun conjectured that a zero sum always occurs when the final entries are p − 2 and p − 1, for every prime p > 3. The [Lean proof](../../proofs/oeis-a346387.lean) checks this original statement. The companion [Switch.lean](Switch.lean) checks the two swap identities and the complementary-inverse formula used in the stronger theorem. The remaining placement and coverage arguments appear in the paper. These files were checked in Lean 4.33.1 with mathlib at `0df444a360eaa60ab8c11dca51a86af692955474`.

Sun's original problem and examples appear in [OEIS A346387](https://oeis.org/A346387). The proof submitted to the formalization project is [PR #61670](https://github.com/lefttosolve2/open-math-agents/pull/61670).
