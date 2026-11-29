# The largest independent set visible through a binary linear map

Let the binary de Bruijn graph have vertices of word length $n$. A rank-$q$ affine sketch labels its words by $q$ binary linear measurements, with optional fixed offsets. Allow any decoder that decides membership from these measurements. Write $\alpha(q)$ for the simple-graph independence number, $\alpha_0(q)$ for the maximum with loops retained, and $N(q)$ for the number of binary rotation necklaces.

**Theorem.** For $1\le q\le n-2$, the greatest cardinality of a simple-graph independent set representable by *any* rank-$q$ affine sketch is exactly
$$
       2^{n-q}\alpha_0(q).
$$
If $q=n-1$, the maximum is exactly $2\alpha_{\mathrm{one}}(q)$, where the all-zero constant may be taken and the all-one constant is forbidden. For even $n$ this gives
$$
       2\alpha(n-1)=2^{n-1}-N(n-1)+2.
$$
In particular this last number is the exact maximum over all noninjective affine sketches at even order. Its only possible kernel is the line spanned by the all-ones word. The best value among all other nonzero kernels is exactly two less. For odd $q\le n-2$ the first formula evaluates to $2^{n-q-1}(2^q-N(q))$. The [odd-order Fourier construction](../odd-proof.md) is the known ingredient evaluating these two expressions.

**Pairs at a prescribed XOR difference.** For any fixed nonzero $d$, the largest intersection $|S\cap(S\oplus d)|$ over *all* independent sets equals the largest size of a $d$-invariant independent set. The intersection is itself invariant and independent, and any invariant independent set attains its own size. Thus among all masks and all independent sets at even order the exact greatest overlap is $2^{n-1}-N(n-1)+2$, uniquely in the bitwise-complement direction. The greatest overlap attained by another nonzero direction is two less.

**Consequence for the full conjecture.** Let $n\ge4$ be even and suppose $S$ attains the simple necklace bound. For every nonzero $d\in\mathbb F_2^n$,
$$
 \frac12|S\mathbin{\triangle}(S\oplus d)|\ \ge\ N(n-1)-\frac{N(n+1)}4-1
     = (1+o(1))\frac{2^n}{n^2}.
$$
Indeed $S\cap(S\oplus d)$ is independent because it is a subset of $S$. It is invariant under translation by $d$, so its membership is visible in the rank-$(n-1)$ quotient by the line spanned by $d$. Subtract its upper bound from $|S|=2^{n-1}-N(n+1)/4+1$. The asymptotic follows from Burnside: a nontrivial rotation of an odd-length word fixes at most $2^{n/3+O(1)}$ words. Each nonzero kernel vector of a noninjective affine decoder pairs words on which that decoder agrees. Consequently even an arbitrary decoder, without the independence restriction, must change this many individual answers to recover a sharp set. Additional position-sensitive bounds can be proved from the [compulsory ordered words](xor-stabilizer.md).

## A spanning ordinary de Bruijn graph in every linear quotient

Ignore output offsets, which only rename the states. Let $V=\mathbb F_2^n$, let $L:V\to W=\mathbb F_2^q$ be onto, and let $K=\ker L$. Let $M$ shift a word left, appending zero; $e$ is the final unit vector. Choose a linear right inverse $J$ of $L$. The successors in the quotient, with all lifts allowed, of state $y$ are exactly
$$
       Ty+U,\qquad T=LMJ,\qquad U=LMK+\langle Le\rangle.
$$
Every state is reachable from zero, since the original graph has that property. Therefore no proper $T$-invariant subspace contains $U$, and $U\ne0$.

The following cyclic-basis step is the finite-field argument underlying Heymann’s controllability lemma. [M. Heymann, 1968](https://doi.org/10.1109/TAC.1968.1099017)

Choose $0\ne b\in U$ and put $v_1=b$. When $v_1,\ldots,v_i$ have been chosen independently with $v_{j+1}\in Tv_j+U$, some $v_{i+1}\in Tv_i+U$ lies outside their span unless $i=q$. Otherwise their span contains $U$ (take differences) and $Tv_i$. It also contains every earlier $Tv_j$ by the defining relation. This would be a proper invariant subspace containing $U$. Define a linear map $A$ by $Av_i=v_{i+1}$ for $i<q$ and $Av_q=Tv_q$. Then $(A-T)W\subseteq U$, so $y\mapsto Ay+\{0,b\}$ gives two allowable successors per state.

Let the functional $\ell$ vanish on $v_1,\ldots,v_{q-1}$ and be one on $v_q$. The coordinates $\ell(y),\ell(Ay),\ldots,\ell(A^{q-1}y)$ give a bijection to the $q$-words: the matrix of these forms on the $v_i$ has zeros before its unit antidiagonal. On moving to $Ay$ or $Ay+b$, the first $q-1$ coordinates move one step left and the last can be freely chosen. This gives a spanning copy of the ordinary directed order-$q$ de Bruijn graph. In particular every representable independent set has size at most $2^{n-q}\alpha(q)$.

**Prescribing the two loop states.** If $\dim U\ge2$, any two distinct loop states of the quotient can be prescribed as the two loops of a spanning copy. Translate one to zero; a translation by a loop state preserves the relation $y'\in Ty+U$. Write $c\ne0$ for the other, so $Tc\in c+U$. Choose $b\in U$ outside the span of $c$. At steps $i<q-1$ of the construction above choose $v_{i+1}$ outside $H_i+\langle c\rangle$, where $H_i$ spans the first $i$ vectors. Failure would place $U,TH_i$ inside that space and then $Tc$ as well, contradicting reachability. At the last step take $v_q$ outside $H_{q-1}$ as before. Since $c\notin H_{q-1}$, the prescriptions $Av_j=v_{j+1}$ for $j<q$ and $Ac=c$ define the feedback on a basis. It still gives the same cyclic list, and both zero and $c$ have self-loops in the resulting subgraph.

## Which loops forbid their projected state?

Put $r=n-q$. Let $Z=\{z:z\in Tz+U\}$ be the subspace of quotient states admitting a loop. Translation by any member of $Z$ preserves all quotient adjacencies. Call a loop state forbidden when at least one lifted arc runs between two distinct original words; a decoder accepting the entire fiber cannot select that state in an independent set. There are exactly two constant self-loops in the original graph.

There are $2^{r+1}$ original arcs projecting to loops. In fact an arc is an $(n+1)$-word, and it projects to a loop precisely when its vector of $n$ successive differences is in $K$. The difference map is onto and each vector has two preimages. The arcs projecting to loops form a vector space, and each state of $Z$ has the same number $t=2^{r+1}/|Z|$ of these arcs. If $t\ge4$ every loop state is forbidden. For $t=2$ at most one is allowed, and for $t=1$ at most two are allowed.

The spanning order-$q$ graph has distinct loop states $0,c$. Translations by elements of $Z$ give copies whose two loops run through the pairs $\{z,z+c\}$ partitioning $Z$. If $r\ge2$, at least one pair consists of forbidden states. This holds immediately for $t\ge4$. For $t=2$ there are $2^{r-1}\ge2$ pairs and at most one allowed state; for $t=1$ there are $2^r\ge4$ pairs and at most two allowed states. In that copy the decoder must avoid both loops. Hence its original independent set has size at most $2^r\alpha_0(q)$.

Attainment for $r\ge2$ uses the projection onto the trailing $q$ coordinates. Pull back any loop-retained independent set under that projection: each shift is a shift downstairs and every selected fiber has $2^r$ words. The one-coordinate trailing lift already appears as Theorem III.6 in Roy D. Bryant’s 1986 thesis. [Covering the de Bruijn graph](https://archive.org/details/coveringdebruijn00brya)

The proof also shows this same upper bound is attained for any sliding XOR filter $y_i=\sum_{j=0}^r a_jx_{i+j}$ with $a_r=1$. It is onto, commutes with shifts, and has fibers of size $2^r$.

## Codimension one

If $r=1$, the four original arcs projecting to loops cannot all be constant self-loops. There is at least one forbidden projected state. Translate the spanning copy so that one of its loop states is forbidden, proving the upper bound $2\alpha_{\mathrm{one}}(q)$ by symbol symmetry.

Use [Lempel's difference map](https://doi.org/10.1109/T-C.1970.222859) with $y_i=x_i\oplus x_{i+1}$. Its fibers are complementary pairs. The fiber of $0^{n-1}$ consists of the two constants, which can both be selected; the fiber of $1^{n-1}$ consists of two adjacent alternating words. Consequently every independent set downstairs that avoids the all-one constant pulls back independently, establishing the matching lower bound for every $q=n-1$. For odd $n-1\ge3$, the odd Fourier construction supplies an optimal simple independent set containing precisely the all-zero constant. Pulling it back is independent and has size $2\alpha(n-1)$, attaining the spanning-graph bound. For $n=2$, pulling back the single zero gives the same conclusion. Every smaller-rank sketch can be refined by adding independent measurements to reach rank $n-1$, without changing its decoder's membership set.

**Uniqueness of the winning kernel.** If the kernel is a line spanned by $d\ne 1^n$, the two distinct constant words project to distinct states. If the lifted loop multiplicity is at least two then every projected loop state is forbidden: no single state receives two physical constant loops. If the multiplicity is one, there are four projected loop states and two are forbidden. Here $\dim U\ge2$, since otherwise the two successors per state of the spanning copy exhaust the entire quotient and there would be exactly two loop states. Use the prescribed-loop version of the spanning lemma on the two forbidden states. In either case this kernel permits at most $2\alpha_0(n-1)$ selected original words. A larger kernel contains a line different from the all-ones line, so the same bound applies. Projection onto the trailing $n-1$ bits attains $2\alpha_0(n-1)$. At even $n$, the odd-order formula gives $\alpha_{\mathrm{one}}(n-1)=\alpha_0(n-1)+1$, proving the two-point gap and uniqueness. In the translation-distance bound one may add two for every mask other than $1^n$.

The [exhaustive check](check_linear_quotients.py) independently constructs each binary linear quotient through the requested small orders, imposes all actual shift conflicts on the decoder, and computes its independence number exactly.

## Extending an optimal complement-invariant construction

Start with any maximum order-$(n-1)$ independent set that permits only its zero constant, and let $T$ be its full successive-XOR preimage at even order $n$. Apart from the all-one quotient state, each omitted state has a selected neighbor by maximality. Every lift of that omitted state has a neighbor in $T$: an outgoing or incoming shift with a specified projected bit determines the appended or prepended bit of the lift. Above the all-one state the two alternating lifts are adjacent. Consequently an independent superset of $T$ can gain at most one word.

More generally, let $S$ be any independent set and put $g=|S|-|T|$. Apart from at most one alternating word, every word in $S\setminus T$ has a neighbor in $T\setminus S$. Each such deleted word has at most four distinct shift neighbors. Therefore
$$
 |T\setminus S|\ \ge\ \left\lceil\frac{g-1}{3}\right\rceil.
$$
For a sharp $S$ at order 36, the exact size of $T$ is 33,378,031,538 and $g=53,065,253$. Starting from even the best complement-invariant construction requires deleting at least 17,688,418 of its words before the final gain is possible.

## Finite-field alphabets

The rank theorem holds with alphabet any finite field of size $a$. Replace the number of lifts per fiber by $a^r$. The cyclic-basis construction uses the single-input subgraph $y'\in Ay+\mathbb F_a b$ and still gives a spanning order-$q$ de Bruijn graph. Its $a$ loop states form a line, and the prescribed-loop argument can select its direction when $\dim U\ge2$.

There are $a^{r+1}$ original arcs projecting to loops (use successive differences over the field). Their multiplicity per state is a power of $a$. The $a$ physical constant self-loops can support at most one allowed state when that multiplicity is $a$, at most $a$ when it is one, and none when it is larger than $a$. For $r\ge2$ the parallel lines in $Z$ number respectively $a^{r-1}$ or $a^r$ in the first two cases, exceeding the number of allowed states. A translated line hence avoids them all. Trailing projection again attains the resulting upper bound $a^r\alpha_0(q)$.

For $r=1$, the kernel of successive differences consists of the constant words, and the only permitted full constant fiber downstairs is the zero state. Distinct lifts inside that fiber are mutually nonadjacent for $n\ge2$. Thus this sketch permits exactly $a\alpha_{\mathrm{one}}(q)$. For any other kernel line the $a$ physical constant loops project to distinct states on a line. If the projected multiplicity is at least $a$, no loop state is allowed; otherwise $Z$ is a plane and the only allowed states are on that line. The prescribed-direction construction and a parallel translation avoid it completely, so the upper bound for such a kernel is $a\alpha_0(q)$, again attained by trailing projection. For odd $q$ the known odd-order construction gives $\alpha_{\mathrm{one}}(q)=\alpha_0(q)+1$, so the winning kernel is unique.
