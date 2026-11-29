# Searching the even-order binary graphs

An n-word is an arc in the de Bruijn graph on shorter words. For each n-word x form two cyclic (n+1)-words by appending either the parity of the digits or its opposite. Rotation supplies two permutations on n-words. Together their successor edges are exactly the two de Bruijn shifts. All rotation orbits have odd length. Each parity family contains one constant singleton.

For a subset attaining the necklace upper bound, both singleton words are selected. Every other orbit of length d = 2h+1 must then contain a maximum independent set of its circular d positions. There are exactly d allowable patterns, the rotations of positions 1,3,…,2h−1. Therefore the search has one variable per shared word and one constraint per orbit, requiring that the chosen membership pattern agree with one of these d possibilities in both parity families.

For speed, guess that a word has positive membership when its sine score exceeds a fixed positive cutoff, and negative membership below the opposite cutoff. The score of x₁…xₙ is the sum of xⱼ sin(j πn/(n+1)). The two constant words are fixed according to the chosen loop convention. With loops retained, both singleton vertices are excluded. Every nonsingleton cycle must still be filled to its capacity. This restriction is a search heuristic. A failing restriction says nothing about the conjecture. The successful certificate is verified by checking every shift and its size, without trigonometry or SAT assumptions.

Delete the impossible patterns from each orbit and propagate word values on which all remaining patterns agree. Order the d possible rotations angularly, so that their temporal shifts advance in steps of two. At any fixed word position the phases that select it form a circular interval of h consecutive angular phases. Once one membership bit is fixed, the remaining domain lies within h+1 consecutive phases, and every other bit's values change at most once across the remaining phase list. Thus the local condition is exactly a chain of thresholds. Signed equalities identify bits changing at the same threshold, and binary implications enforce the ordering of successive thresholds. An orbit with no pinned bit is encoded by conditioning on either value of one word and encoding the two resulting half-arcs. Signed union-find compresses unconditional equalities before output.

A C++20 compiler, Python 3.9+ and CaDiCaL are sufficient. The solver's exit status 10 indicates a satisfying assignment. Run these commands in the verification directory for the simple graph at order 24.

```sh
c++ -O3 -std=c++20 even_guided.cpp -o even_guided
./even_guided 24 0.82 order24.cnf order24.map
cadical -q -w order24.sol order24.cnf
python3 pack.py 24 order24.map order24.sol binary-24.bits order24.map.equiv
python3 even_certificates.py 24 binary-24.bits
```

For the graph with both loops retained, pass `--loops-retained` to the generator after the map filename, and pass the same flag to the verifier. At order 26 the simple-graph encoding contained 2,086,997 variables and 6,397,640 clauses after compression.

The [large-order generator](investigation/guided_large.cpp) was used for orders 28 and 30. At order 30 it produced 33,896,679 variables and 111,174,296 clauses. Four passes assigning pure literals reduced the instance to 8,132,561 variables and 49,693,182 clauses. CaDiCaL found a model of the reduced instance. Lifting the fixed literals gave the simple witness; toggling the 31 high-ones chain words gave the loop-retained witness. Both bitmaps can be verified directly using the commands above with order 30 and the corresponding certificate.

The packed bitmap uses one bit per word in ascending ordinary binary word order, least-significant bit first within each byte. Different valid SAT models may yield different bitmaps with the same maximum cardinality.
