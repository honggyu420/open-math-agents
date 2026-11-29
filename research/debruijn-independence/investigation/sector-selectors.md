# Exact full-graph values at orders 40 and 42

| Binary word length | Simple maximum | Maximum with both constant loops retained | Circular descent masks with at least one mark | Selector deletion checks |
| ---: | ---: | ---: | ---: | ---: |
| 40 | **536,347,135,501** | **536,347,135,500** | 9,030,450 | 93,303,705 |
| 42 | **2,147,883,179,842** | **2,147,883,179,841** | 22,542,396 | 245,371,900 |

For both orders a single explicit independent set meets the necklace upper bound. Each row covers the whole graph. The two certificates together are under 3 MiB. At order 36 the same selection method reproduces the previously established number 33,431,096,791 with 1,459,960 necklace leaders and 13,470,392 verified deletion conditions. The assertion at arbitrary even order remains open.

## Independently verifying the answers

Download the [order-40 bitmap](../certificates/descent-40.bits.gz), [order-42 bitmap](../certificates/descent-42.bits.gz) and [integer verifier](verify_descent_certificate.cpp). From the research directory run

```sh
c++ -O3 -std=c++20 investigation/verify_descent_certificate.cpp -o /tmp/check-descent
gzip -dc certificates/descent-40.bits.gz > /tmp/descent-40.bits
gzip -dc certificates/descent-42.bits.gz > /tmp/descent-42.bits
/tmp/check-descent 40 /tmp/descent-40.bits
/tmp/check-descent 42 /tmp/descent-42.bits
```

The raw SHA-256 digests are `f9a5019db8f0dc2c3fac8d6b42cf894dbbf8033f865ea231de0b3cf6b82e4f34` and `6a206a46977605299be02e137b7674a607a32934dc9d810fb4a6190d219fb581`, respectively. The verifier reads one bit per set of possible visible descents. It checks all consecutive windows on every circular descent mask, independently counts the corresponding binary words, and verifies the total number of binary necklaces by Burnside's formula. The two counts of binary necklaces are 53,634,713,552 and 204,560,302,844. In each case the lower bound equals the upper bound $1+2^{n-1}-N_2(n+1)/4$. Toggling membership of the $n+1$ nondecreasing words gives the loop-retained set of size one less. This changes membership only on circles with zero or one descent, where direct inspection gives the looped bound. [Bitmap definition, multiplicities and transfer](descent-quotient.md)

## Circular intervals for the deletion condition

Set $m=2h+1$ and write $[x]_m$ for the residue from 0 through $m-1$. Initially take $m$ prime. A descent selector chooses a marked position $a(D)$ in every nonempty circular mask $D$ without adjacent marks. It must commute with rotation. For every $j\in D$ other than the chosen mark, deleting $j$ must preserve the parity of the clockwise distance from $j$ to the choice. A selector on all masks gives a sharp independent set. [Proof of the selector criterion](descent-selector.md)

Write $t_x=[hx]_m$. For $d=[a-j]_m=2k+1$ the angular difference $[t_a-t_j]_m$ is $h-k$, between 1 and $h$. For $d=2k>0$ it is $m-k$, between $h+1$ and $2h$. Thus the two possible parity classes for $a\ne j$ are two consecutive open semicircles of grid points, separated by $t_j$. A candidate upper leader $a=j$ imposes no condition on the lower choice. For each upper mask $D$ and deletion $j$, forbid the two products
\[
  (t_{a(D)}\in A_{j,s})\quad\text{and}\quad
  (t_{a(D\setminus\{j\})}\in A_{j,1-s}),\qquad s=0,1,
\]
where $A_{j,1}=t_j+\{1,\ldots,h\}$ and $A_{j,0}=t_j+\{h+1,\ldots,2h\}$. Coordinates of a stored lower necklace are rotated back to the upper frame before the comparison.

For each mask, sort its remaining candidates in angular order and cut the circle at a largest empty gap. Represent its chosen rank $r$ with threshold variables $T_k=[r\ge k]$. Require $T_{k+1}\Rightarrow T_k$. A circular halfspace meets the list in at most two ordinary intervals. Avoiding a product of two such intervals needs at most four literals, since $r\notin[l,u)$ means $\neg T_l\lor T_u$, omitting constant endpoints. Splitting the two circular intervals gives at most four clauses per product. This encodes all choices in the given domains exactly.

If every candidate domain fits inside $h+1$ consecutive angular sites, cut at the beginning of such an arc. Each intersection above is empty, full, an initial segment or a final segment. A halfspace cannot contain a strict middle interval or two separated end intervals in a support of span at most $h$: its two boundary crossings are at least $h$ steps apart. Avoiding each product now needs at most two literals. Thus, for **any number of marks**, extension inside prescribed semicircles reduces to 2-SAT. Prescribing successful semicircles in advance remains a separate problem. Maximizing the number of retained candidates independently on each mask, with numerical tie breaking, already causes contradictory deletion requirements at $m=37$.

The implemented search first fixes the verified one- and three-block rules from the [five-block construction](prime-selector-five-table.md). All choices with five or more odd gaps start free. It prunes any value with no support at one of its deletions and repeats in both directions. At $m=41$ only 57,602 of 9,030,450 surviving domains span more than a semicircle. The unrestricted circular encoding retains those domains. Signed equalities between threshold variables are merged before solving.

| Circumference | Variables after merging | Distinct unit or binary clauses | Distinct longer clauses |
| ---: | ---: | ---: | ---: |
| 37 | 1,356,168 | 3,006,275 | 287,156 |
| 41 | 10,492,265 | 24,327,309 | 1,166,241 |
| 43 | 25,390,524 | 55,700,966 | 2,420,697 |

## Reproducing the search

The [search generator](sector_search.cpp) writes DIMACS and two little-endian metadata files. The [decoder](decode_sector_selector.cpp) recovers the leaders, reconstructs each nonempty linear mask from its completion with both hidden bonds empty, and can check every nonwinner deletion directly. A different satisfying assignment can produce a different bitmap certifying the same value. For order 40 run

```sh
c++ -O3 -std=c++20 investigation/sector_search.cpp -o /tmp/sector-search
c++ -O3 -std=c++20 investigation/decode_sector_selector.cpp -o /tmp/sector-decode
/tmp/sector-search 41 20 /tmp/sector41
cadical --sat -w /tmp/sector41.sol /tmp/sector41.cnf
/tmp/sector-decode 41 /tmp/sector41 /tmp/sector41.bits --check-deletions
/tmp/check-descent 40 /tmp/sector41.bits
```

Use circumference 43, mark limit 21 and verifier order 42 for the other certificate. Only the bitmap and integer verifier are needed for either numerical conclusion. At composite circumference, repeated descent masks can force distinct binary necklaces to share the same pattern. This prevents this prime-length argument from proving the full conjecture.
