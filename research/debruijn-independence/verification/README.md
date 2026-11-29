# Lean certificate for the exact value at order 16

The final theorem states
`OMA.S_oeis_a006946.indepNum 16 = 30841`.
The five source files implement the certificate and its two mathematical bounds.

- `Cert.lean` interprets integer bit positions as Boolean words, proves the connection with the upstream directed shift, and counts a certified independent set.
- `Instance16.lean` supplies that set as one hexadecimal integer. All 30,841 selected vertices pass the edge test.
- `Upper.lean` checks an arbitrary covering family of cycles. It verifies the covering bitset and every edge of each nontrivial cycle. An independent set occupies at most half of each cycle, rounded down, with allowance for a singleton.
- `Upper16.lean` supplies seeds for 3,856 cycles. Their certified capacities sum to 30,841.
- `Exact16.lean` combines the bounds by antisymmetry.

The lower and upper proofs use the existing project definition of the independence number. Each numeric word is read least-significant bit first. A one-bit numeric child gives a shift in the reverse direction on these function-valued words. The two directions are equivalent for the project's underlying undirected graph. Self-loops are excluded exactly as in its definition. The proof checks these facts in Lean.

## Replay

Use Lean 4.33.1 and mathlib commit `0df444a360eaa60ab8c11dca51a86af692955474`. From a configured mathlib checkout at that commit, run the following, substituting the paths to these files and to the upstream open-math-agents checkout.

```sh
lake env bash /path/to/verification/replay.sh /path/to/open-math-agents
```

The script copies the upstream statement unchanged to a new temporary build directory and compiles the modules in order. It prints the temporary directory and leaves the checked proof objects there. A warning about the conjectural theorem in the imported statement is expected. The certificate derives the finite result from the graph definitions. Its axiom audit reports `propext`, `Classical.choice` and `Quot.sound`.

Both order-16 inequalities were independently kernel-checked against the unmodified upstream statement. For the final antisymmetry check under a 1.5 GB resident-memory limit, the two checked proof objects were linked against a narrower import context carrying the four identical upstream graph declarations. The full-umbrella replay above may require more memory even while importing mathlib. The certificate contains ordinary Lean proofs and closed reductions. It uses no external SAT solver for replay.
