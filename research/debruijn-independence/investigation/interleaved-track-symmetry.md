# How much symmetry between interleaved tracks can an independent set retain?

Write \(n=k\ell\), \(k\ge2\), and read a binary word row by row in a rectangle with \(k\) columns. Its columns are tracks \(a_1,\ldots,a_k\), each a binary \(\ell\)-word. Let \(\sigma\) cyclically permute the columns while keeping every row aligned. One de Bruijn successor is obtained by replacing the first track by any ordinary successor \(a_1'\) in \(B(\ell,2)\) and moving it to the end:
\[
 (a_1,\ldots,a_k)\longrightarrow (a_2,\ldots,a_k,a_1').
\]
In particular for two tracks a set is an ordinary binary relation \(R\) on the \(\ell\)-words, and it is loop-retained independent if and only if the Boolean square \(R^2\) is disjoint from the adjacency relation of \(B(\ell,2)\). Removing physical self-loops allows only the exceptional composable pair with both relations at the same constant track.

## Exact symmetric reduction

Let \(H_\ell\) denote the simple undirected de Bruijn graph on the nonconstant \(\ell\)-words, retaining all shifts between them. A \(\sigma\)-invariant independent set, after discarding its possible constant words, is exactly a cyclically invariant independent set of the Cartesian graph power \(H_\ell^{\square k}\). In the simple convention either physical constant can always be added to such a set for \(\ell\ge2\).

Indeed if any track is constant one can move it to the first track by \(\sigma\), then shift it into itself. This makes two members of the same column orbit adjacent unless the whole word is constant. For nonconstant tracks closure under \(\sigma\) turns replacement of the first track by its successor into the condition forbidding either direction of that replacement in any single coordinate. These are precisely the Cartesian edges. The converse follows from the displayed successor rule. The only nonconstant neighbors of a constant physical word have at most one minority bit, and therefore have a constant track. Thus adding constants in the simple graph causes no conflict.

For example at \(\ell=2\), the two nonconstant tracks form a single edge. The symmetric maximum in the loop-retained graph is exactly \(2^{k-1}\), by taking the even parity class of its Cartesian power. At \(\ell=3\) the answer is exactly \(6^k/3\). Add two to each formula in the simple convention.

More generally write \(q=2^\ell\) and let \(A_k\) be the symmetric loop-retained maximum. At every \(\ell\ge3\),
\[
 \frac{(q-2)^k}{3}\ \le\ A_k\ \le\ \frac{(q-2)^k+2(q-8)^k}{3}.
\]
For the lower bound, properly three-color the nonconstant tracks. Give color 1 when the initial constant run has even length. For odd length give color 0 to a word beginning with zero and color 2 to one beginning with one. A shift that retains the first letter changes the parity of the run. When the first run has length one, neither possible new color agrees with the old one. On the Cartesian power take the sum of the colors modulo three. Each color class is cyclically invariant and the largest contains at least one third of the tuples. For the upper bound the two distinct cyclic binary streams 001 and 011 give two disjoint triangles in \(H_\ell\). Partition each coordinate into those two triangles and the remaining \(q-8\) vertices. On every product cell with a triangle factor, at most one third of the tuples are independent, by fixing all the other tracks. Only the remaining \((q-8)^k\) tuples escape this bound. This also proves the exact \(\ell=3\) result.

## Every unrestricted maximizer must break column symmetry

For any independent set \(S\), put \(K=\bigcap_{i=0}^{k-1}\sigma^i S\). Tracing changes around each incomplete column orbit gives
\[
 |S\triangle\sigma S|\ \ge\ \frac{2}{k-1}\big(|S|-|K|\big).
\]
On an orbit of length at most \(k\) with some but not all sites selected, at most \(k-1\) sites belong to \(S\), and at least two transitions occur. The exact reduction and a one-coordinate fiber bound give \(|K|\le (2^\ell-2)^{k-1}\alpha_0(B(\ell,2))+2\delta\), where \(\delta=1\) for the simple convention and zero otherwise.

In particular, fix \(k\ge2\) and take even multiples \(n=k\ell\) growing to infinity. For **every** maximum independent set, in either convention,
\[
 |S\triangle\sigma S|\ge (1-o(1))\frac{2^n}{n}.
\]
The same holds for near-optima within \(o(2^n/n)\) of the maximum. The existing [full-graph construction](unit-disk-asymptotic.md) gives \(|S|\ge2^{n-1}(1-1/n+o(1/n))\) in this range. The odd rotation upper bound for odd \(\ell\), and the even necklace upper bound for even \(\ell\), both give \(\alpha_0(B(\ell,2))\le2^{\ell-1}(1-1/\ell+O(1/\ell^2))\). Substitution proves the result without assuming the conjecture. For \(k=2\) this operation simultaneously swaps the two letters of every consecutive pair.

## The optimum among equivalence relations on two tracks

At two tracks restrict \(R\) on the nonconstant tracks to an equivalence relation. Thus both tracks must lie in the same color class of a proper coloring of \(H_\ell\). Each class of size \(s\) contributes \(s^2\) words. Suppose \(\ell\) is even, \(\ell\ge4\), and the loop-retained necklace bound is attained at order \(\ell\); put \(a=2^{\ell-1}-N_2(\ell+1)/4\). The exact maximum within this restriction is
\[
 2a^2+(2^\ell-2-2a)^2+2\delta .
\]
For an attaining directed cut, the upward and downward arcs form two disjoint independent sets of size \(a\). The other nonconstant words are also independent. Indeed every nonconstant necklace of circumference \(\ell+1\) has just one monochromatic window per primitive period. Two distinct consecutive such windows would violate this condition on their joint circle. The two constants lie in neither cut and are left out of \(H_\ell\). This gives a three-class partition with sizes \(a,a,2^\ell-2-2a\), the third no larger than \(a\) by independence. Conversely no class may exceed \(a\), and with that cap the sum of squares at fixed total is maximized by filling two classes to the cap and putting the remainder in one. The computation uses the known full results at \(\ell=40,42,46\), for instance, giving exact restricted values at the doubled orders. This restriction only concerns equivalence relations; general interleaved tracks can carry arbitrary relations.

[Finite checks of the Cartesian reduction](check_interleaved_tracks.py)
