# Exact induced graph for eight descents or five odd descent gaps

Let $n=2h\ge4$, $m=n+1$, and $\gcd(m,105)=1$. Induce the binary de Bruijn graph on the **union** of two word families: those with at most eight linear descents $10$, and those whose successive descent-start positions change parity at most five times. Call the induced graph $U_n$. Put
$$
O=\frac{2z^3}{(1-z^2)^2},\qquad
E=\frac{z^2(1+z^2)}{(1-z^2)^2},\qquad
K=\frac{O}{1-E}=\frac{2z^3}{1-3z^2}.
$$
Let $\delta=1$ when the two constant loops are removed and $\delta=0$ when they are retained. The independence number and vertex count are
$$
\begin{aligned}
\alpha(U_n)&=\delta+\tfrac12[z^m](hF+B),\\
|V(U_n)|&=1+\tfrac12[z^m](mF+2B),\\
F&=K+K^3/3+K^5/5+O^7/7+O^7E,\\
B&=OK^6-O^7-6O^7E+15O^7E^2+O^9.
\end{aligned}
$$
The [whole-block extension](whole-five-block-extension.md) constructs one selector on every mask needed by the union.

| Word length | Vertices | Simple independence number |
| ---: | ---: | ---: |
| 22 | 4,194,304 | 2,005,972 |
| 28 | 267,449,728 | 129,133,467 |
| 40 | 950,116,390,656 | 463,952,356,877 |
| 66 | 20,148,174,688,452,058,624 | 9,940,429,195,917,035,830 |
| 100 | 24,127,202,558,927,988,637,543,209,408 | 11,963,137,413,949,996,963,840,327,287 |

On a full nonconstant circular necklace of circumference $m$, all $m$ words from omitting one site are in $U_n$, and exactly $h$ are selected. Each circular gap of length $g$ between consecutive descents allows $g-1$ ascent offsets; the decorated odd and even gaps have series $O$ and $E$. The [five-block formula](prime-selector-five-table.md) counts the full circles with one, three or five odd gaps by $K+K^3/3+K^5/5$. The two newly full cases have seven marks with seven odd gaps, or eight marks with seven odd gaps. Rooting at a descent gives their respective unrooted series $O^7/7$ and $\binom87O^7E/8=O^7E$. These circles are primitive by coprimality.

On a boundary circle the only admitted omissions hide a descent; two omissions hide each such descent, and exactly one is selected. A $k$-descent circle with seven odd gaps originally contributed one for every chosen mark whose two neighboring gaps were odd. Over all $k$ this gives $OK^6$ included choices, and at a fixed $k$ the pointed series is $\binom{k-2}{5}O^7E^{k-7}$. When the seven- and eight-mark circles become full, remove their old boundary contributions $O^7$ and $6O^7E$. When $k=9$, every hidden descent now leaves at most eight: for seven odd gaps replace $\binom75=21$ by $\binom97=36$, a net $15O^7E^2$. For nine odd gaps add $O^9$. All remaining formerly excluded circles retain their earlier boundary count. Every contributing boundary circle has either seven odd gaps or nine marks, so is primitive in the stated orders. Adjacencies of touching omission pairs are handled by their common lower mask, as in the [eight-descent proof](universal-eight.md).

Each nonconstant linear word is counted by its two binary circular completions, counting incidences. The two constant circle contributions are included by the isolated $1$ in the vertex count and by $\delta$ in the extremal count. This gives the formulas.

Run `python3 investigation/check_eight_or_five.py`. Besides evaluating the rational coefficients, the checker enumerates all nonadjacent-mark necklaces at word lengths 22 and 28, recovers the selected linear-word bits from the extended physical selector, verifies independence and attainment on every necklace, and separately sums the exact linear ascent multiplicities. At order 28 both counts agree with the formula and the union is a proper induced subgraph.
