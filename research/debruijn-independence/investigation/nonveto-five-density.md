# Covering at least 85.45% of the nine-descent necklace layer

For odd $m$ coprime to 105, one selector attains the necklace bound on the full eight-descent domain, the [unlimited separated-cluster and short-arc domains](clone-stable-eight.md), and every five-odd-gap circle containing **no five-submask whose contextual leader differs from its ordinary leader**. The last domain has no limit on the number of marks or on within-block spacings.

As $m$ tends to infinity in these orders, its proportion among **binary necklaces with nine descents and five odd gaps** has lower limit at least $0.9980828941$. Counting also the one- and three-odd-gap cases gives a lower limit of **0.8545251744 among all nine-descent binary necklaces**. The unrestricted conjecture asks for simultaneous sharpness on every necklace.

## Joint selector

Use the [clone-compatible eight-layer tables](clone-stable-eight.md). On five-block masks satisfying the displayed absence condition, elect by the [ordinary five-block scan](seven-point-switches.md), with the six-mark endpoint table used by this eight-layer rule. The three changed switches only move previously legal decisions toward retention. On this added domain the six-point switches coincide with the published eight-density table because each changed key requires a changed five-submask. The old scan is deletion-compatible on five blocks of arbitrary size with the ordinary lower rule. When a deletion leaves at most three blocks, the ordinary and contextual rules agree here: if an accepted candidate were vetoed, the five witnessing marks alone, consisting of $x,r,b,y,c$, would produce the same rejection. The only vetoed candidate $x$ in that isolated submask precedes its winning endpoint and passes the ordinary cutoff. Thus it would witness a changed five-submask. Absence of such a submask is inherited by all deletions. Through seven marks this choice coincides with the eight-layer lower rule; at eight it can replace a previous tie.

For the union with separated clusters, use these new five-block choices also on the representatives. Giving this domain priority over the remaining clustered choices is consistent. Its scan preserves the winning cluster on collapse: each distinct slot preceding the winning block's right-end slot passes exactly the same tests on every copy, and a test inside the right-end slot can only change the winner within it. The property of containing a changed five-submask is likewise invariant on collapse. The witness must use five distinct slots since coinciding $x,r$ or $y,c$ cannot produce a veto pattern, as proved in the [coalescence lemma](clone-stable-eight.md). Replacing its sites by any representatives preserves the witness and its parities. Thus when deleting a mark from a nonsingleton cluster the number of blocks and the five-submask condition stay fixed. In particular the rank proof inside a winning cluster never crosses the new priority boundary. A deletion of a singleton losing cluster sees only the winning representative's cluster; the representative rule is legal because each eight-mask can independently re-elect a legal endpoint. The same argument applies on entering the three-block priority. On the short-arc overlap the scan gives the first mark. Its right-end block and each individual candidate test depend on at most six sites, and all such short-arc masks select their first mark. All the added domains are hereditary; any remaining eight-mask uses its original legal election.

## An exact first-moment bound that counts binary decorations

A necessary condition for a changed five-submask is a cyclically ordered and rooted occurrence of one of the two 15-grid patterns $(9,4,9,5)$ and $(4,9,5,8)$, with the five successive gap parities $(0,1,1,0,1)$. Upper-bound the missed proportion by the **expected number** of these occurrences. This counts each occurrence, including any overlaps, and therefore bounds the probability of at least one from above.

Root a $k$-descent circle at a descent. Without binary decorations its $k$ positive normalized spacings are asymptotically uniform on the simplex. If those spacings are $g_i/m$, the number of binary decorations is $\prod_i(g_i-1)$, so including decorations gives the Dirichlet law with each parameter equal to two. For fixed $k$ the lattice sums in each admissible gap-parity class have the same leading term, by Riemann sums. Hence the choice of the five odd gaps is uniform among $\binom{k}{5}$ even after conditioning on the limiting normalized spacings. Rooting multiplies every primitive necklace count by the same factor $k$; imprimitive necklaces have lower order for fixed $k$, and at $k=9$ primitivity already follows from coprimality with 3.

For an ordered choice of five designated descents, write $a_i\ge1$ for the numbers of successive original gaps between them, with $\sum a_i=k$. There are $k$ choices of the root for each such composition on a given necklace. Let $H(a)$ count the ways of placing five odd original gaps among these five groups with the required aggregate parities. With $v=(0,1,1,0,1)$ this is
$$
H(a)=[z^5]\prod_{i=1}^5\sum_{j\equiv v_i\ (2)}\binom {a_i}j z^j.
$$
For the binary count the five normalized aggregate spacings have Dirichlet parameters $2a_i$. For undecorated masks they have parameters $a_i$. Denote the factor 2 or 1 by $d$ and set $e_i=d a_i-1$.

Consider one target pattern $(b_1,b_2,b_3,b_4)$, with the bins listed in fractional-rank order. Coordinates on the circumference-15 circle are $0$ and the sorted numbers $b_j+f_j$ for $0<f_1<f_2<f_3<f_4<1$. Write $f_j=t_0+\cdots+t_{j-1}$ in barycentric coordinates $\sum_{j=0}^4t_j=1$. The five consecutive spacings are nonnegative linear forms $L_i(t)$. Their values at the five simplex vertices are integers $v_{ji}$. The Dirichlet probability for this chamber is exactly
$$
15^{-(dk-1)} [z_1^{e_1}\cdots z_5^{e_5}]
\prod_{j=0}^{4}\frac{1}{1-\sum_i v_{ji}z_i}.
$$
Indeed the Dirichlet normalizer is $(dk-1)!/\prod_i e_i!$, the coordinate Jacobian contributes $15^{-4}$, and the spacing powers contribute $15^{-\sum_i e_i}$. Integrating barycentric monomials uses $\int t^u=\prod_j u_j!/(\sum_j u_j+4)!$. Expanding the generating product gives precisely these coefficients after cancellation. Thus if $C(e)$ denotes the sum of the two coefficient extractions, the conditional occurrence expectation is
$$
E_{k,d}=\frac{k}{\binom{k}5\,15^{dk-1}}\sum_{a_1+\cdots+a_5=k}H(a)\,C(da-1).
$$

For $k=9$ the exact mask expectation is $10{,}249{,}847/5{,}980{,}078{,}125$. The binary expectation is
$$
E_{9,2}=\frac{1{,}322{,}195{,}088{,}420{,}266{,}803}{689{,}682{,}877{,}349{,}853{,}515{,}625}
 = 0.0019171058639\ldots.
$$
At most that fraction of the five-odd-gap binary layer can be missed in the limit. On all $k$-descent necklaces, the numbers of odd gaps $1,3,5$ have limiting probabilities respectively $\binom{k}{1}/2^{k-1}$, $\binom{k}{3}/2^{k-1}$ and $\binom{k}{5}/2^{k-1}$. Consequently the entire-layer lower bound is
$$
\frac{\binom{k}{1}+\binom{k}{3}+\binom{k}{5}\max(0,1-E_{k,2})}{2^{k-1}}.
$$
For $k=9,10,11,12$ this is, respectively, at least **85.4525%, 74.4186%, 61.9828%, and 49.5264%**. Separated seven-block configurations give additional coverage and have been omitted from these numerical bounds.

The [exact checker](check_nonveto_five.py) also derives $E_{9,2}$ independently by evaluating the weighted lattice sum in each order-simplex dilate $q=0,\ldots,17$. Nested finite sums of powers give an ordinary polynomial in $q$ of degree at most 17. Its seventeenth finite difference is $17!$ times its leading coefficient, the required integral with its explicit normalization. The two exact fractions agree. The same script checks 26,732 nonwinner deletions on the combined selector.
