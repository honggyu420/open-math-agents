# A resolution proof for one fixed Ramsey graph pair

Take graphs on 8 and 16 vertices with edge masks `59186376` and `0xcb94e332f53ae143a3b6933356490b`. For any coloring of the 128 edges between them, the resulting graph contains a red clique on four vertices or a blue clique on five. For an edge with endpoints `i < j`, bit `j*(j-1)/2+i` of its mask is one for red. This is the H3 step in the [upstream Lean statement](https://github.com/lefttosolve2/open-math-agents/blob/9b9299771c2f4704ce1b39f9e5261dc93948c850/reductions/RamseyNumbers.ramsey_number_four_five.R1.H1.R1.H2.R1.H4.R1.lean) and has its own [Left to Solve problem page](https://lefttosolve.com/p/RamseyNumbers.ramsey_number_four_five.R1.H1.R1.H2.R1.H4.R1.H3).

## Reproduce the computation

With Python 3.8 or later and CaDiCaL 2.1.2 on your path, run:

```sh
python3 verify.py --out resolution-proofs
```

The output directory must be new. The program writes the 30 CNFs, LRAT traces, packed resolution proofs and a summary. Set `--solver /path/to/cadical` to select an executable. Omitting `--out` uses a temporary directory. The recorded run from 29 November 2026 ends after 84,927 verified resolution chains. The per-orbit counts are in [expected.json](expected.json). Solver versions and settings can change the derivations.

## Why this covers every coloring

1. A potential counterexample gives one Boolean variable for each crossing edge. For each pair of internally red cliques with a total of four vertices, at least one crossing edge between them must be blue. For internally blue cliques totaling five, at least one crossing edge must be red. The generator enumerates the 2,544 clauses resulting from nonempty parts on each side. Any coloring without the required clique must satisfy every one.
2. Relabel each side by an automorphism of its fixed graph. This preserves clique sizes and colors. Among the finite orbit of a crossing matrix, choose the one whose bits, read by column and then by row, give the lexicographically largest sequence. The generator enumerates all adjacency-preserving permutations on each side. There are 16 on the left and eight on the right. The maximum satisfies every prefix of every comparison with a relabeling. Its first column must therefore be maximal under the left permutations. Trying the 256 possible column words gives exactly 30 maxima.
3. In each case, fix those eight bits. For each nonidentity pair of automorphisms, the computation enforces the lexicographic comparison through the first 12 positions where coordinates can differ. Auxiliary variables record whether the preceding bits are still equal. A maximal matrix admits these settings, even when the corresponding bits of a particular coloring happen to agree. These comparisons and the eight fixed bits preserve every possible counterexample in its canonical case.
4. CaDiCaL generates a trace for each case. The first Python pass checks reverse unit propagation and trims to the clauses needed for a contradiction. A separate replay starts from the original DIMACS clauses and combines two clauses only when exactly one variable occurs with opposite signs. It checks every resolution chain and requires the empty clause. Thus a solver status alone cannot complete a case. Every canonical case yields a contradiction.

Cole Dexter developed the generic Lean graph-gluing certificate method for a neighboring graph pair. This package supplies the generator, certificates and separate Python replay for the masks above. Pavel Akhtyamov submitted an earlier four-way reduction of this same target based on three crossing edges. The computation here covers the entire fixed pair. Full upstream Lean acceptance has separate status on the problem page. [Dexter's checker](https://github.com/lefttosolve2/open-math-agents/pull/52414) · [Akhtyamov's reduction](https://github.com/lefttosolve2/open-math-agents/pull/68191)
