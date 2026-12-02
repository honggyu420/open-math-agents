# An exact local obstruction on 12.6222 percent of the quintuple layer

At each odd prime circumference $m$, require the leaders of all pure triples to be their affine maxima. For each pure quintuple, test its five possible leaders against *all* its adjacent-pair contractions to pure triples. In the limit $m\to\infty$ exactly $142/1125=0.1262222\ldots$ of pure quintuple necklaces have **neither affine extremum** among their locally admissible leaders. The same holds with affine minima on all triples. By [triple rigidity](affine-quintuple-density.md), every compatible full skeleton therefore uses a strictly nonextremal leader on at least this fraction up to $o(1)$. Other five-mark necklaces impose additional same-size constraints. The fraction here describes exactly what the individual contractions alone force.

The previously proved [complete five-mark construction](prime-selector-five-table.md) exhibits one globally compatible choice across the five-mark layer for every prime $m>5$. Its fraction of nonextremal leaders tends to $6196/10125=0.611950617\ldots$. Thus its leaders satisfy the local lower bound with room between these two quantities.

## How the geometric chamber count works

Rebase the five physical marks at one of them, giving $0=x_0<x_1<\cdots<x_4<m$. For the upper affine order, comparisons occur at $x_i-x_j=(i-j)m/5$. The affine order on any surviving child uses differences of coordinates at multiples of $m/3$, with ranks computed in the child. Both these families of hyperplanes belong to the common $1/15$ grid. The physical clockwise parity test reduces to rank parity because the five gaps are odd.

Order the fractional parts of $15x_i/m$, $1\le i\le4$. Read the four accompanying integer bins $0,\ldots,14$ in increasing order of fractional part. All $15^4$ resulting records describe equal-volume chambers in the simplex of five-gap proportions. Indeed, one can take four independent uniform points on the circle and sort them; their integer bins before sorting are independent uniform, and sorting fractional parts only permutes those bins independently. The representative of a record $(b_1,\ldots,b_4)$ has circumference 75 and sites $0$ and $5b_i+i$, sorted. Every geometric comparison used by the affine checks is constant in the chamber. In particular there are no affine ties at the representative. The parity tests use physical rank, independent of the representative's coordinate parities. For the original prime circumference $m>5$, coincidences between the fractional parts are impossible. Writing each of the five physical gaps as $3+2j$ shows that the normalized gap counts converge to uniform volume on the simplex. Every prime necklace has exactly five rootings; both affine rank and local eligibility are equivariant.

For each candidate upper rank $t$ and each second erased rank $j$, its upper phase is $[t-j]_5\bmod2$. A one forbids a one at the root $j+1$ of the smaller circle after erasing ranks $j-1,j$. The [checker](check_affine_quintuple_chambers.py) computes the lower affine winner on the actual three surviving coordinates and its phase relative to that first survivor. It tests every candidate in every chamber and separately tests both global choices of affine orientation on triples.

| Nearest allowed affine rank to an extremum | Chambers, affine-max triples | Chambers, affine-min triples |
|---|---:|---:|
| Distance 0 (an extremum is admissible) | 44,235 | 44,235 |
| Distance 1 (only interior ranks are admissible) | 6,390 | 6,390 |
| Distance 2 (only the median rank is admissible) | 0 | 0 |

The distance here orders the five affine scores from smallest to largest. Every chamber has a locally allowed leader, and the five scores are distinct. The local fraction follows by dividing 6,390 by 50,625.

Finally the checker replays the [published universal cutoff table](prime-selector-five-table.json) on each chamber, verifies that its chosen leader passes every contraction and records its affine rank. From smallest through largest the counts are **20, 6,390, 13,285, 11,305, 19,625**. The preceding table and this construction solve different counting problems: the former allows each quintuple to pass its own triple tests independently, while the latter also satisfies all the same-size transfer constraints simultaneously, as proved in the [universal construction](prime-selector-five-table.md).
