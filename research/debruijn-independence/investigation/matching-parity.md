# Parity of common-hole matchings, and a symmetry obstruction for context matchings

Let $n\ge4$ be even and $m=n+1$. A binary $n$-word labels the edge between the two rotation necklaces obtained by appending zero and one. A *common-hole matching* pairs necklaces by words that are to be omitted. A *context matching* uses precisely the equal-color edges from the context-color criterion. The latter is stronger. [Definitions and equivalence tests](necklace-holes.md)

## An odd family with prescribed symmetry

On the nonconstant necklaces, allow only labels beginning with an odd run of ones and ending with an odd run of zeros. The number of labeled perfect matchings in this graph is odd. At every even order there is consequently an allowed perfect matching invariant under reverse complementation of words. For the full necklace graph with both constant necklaces retained and all labels allowed, the number of labeled perfect matchings is also odd. In this case one can simultaneously preserve reversal and complementation.

Here is a more general counting statement. Let an odd-order group $G$ permute the coordinates of an odd-dimensional cube $Q_s$. Retain an edge for every orbit of edges, even when their vertex-orbit endpoints agree with those of another edge. Let $\mathcal O$ be the coordinate orbits, and put one variable $z_O$ on all quotient edges in direction orbit $O$. Write $p$ for the number of vertex orbits on each side, equal by global bit complementation. Then the generating polynomial of labeled perfect matchings, with a factor $z_O$ for each matched edge of direction orbit $O$, satisfies

$$
 P(\boldsymbol z)\equiv\left(\sum_{O\in\mathcal O}z_O\right)^p\pmod2 .
$$

In particular every single coordinate orbit supports an odd number of perfect matchings. This remains true on a composite circumference when an individual distinguished gap cannot be chosen equivariantly inside a periodic mask.

**Proof.** Work over $\mathbb F_2[\boldsymbol z]$. Let $T_i$ flip coordinate $i$. These involutions commute. The weighted adjacency $A=\sum_i z_{O(i)}T_i$ has square $L^2I$ where $L=\sum_Oz_O$, because each coordinate orbit has odd size. Restrict to $G$-invariant functions. Each quotient adjacency coefficient between two vertex orbits is the weight sum of the edge orbits joining them. In fact, an edge orbit joining $U,V$ contributes precisely $|E|/|U|$ neighbors at a representative of $U$. That integer is odd, as every orbit size divides $|G|$. The restricted matrix is therefore symmetric, with off-diagonal blocks $B,B^{\mathsf T}$. Thus $BB^{\mathsf T}=L^2I$. Taking determinants gives $(\det B)^2=L^{2p}$, hence $\det B=L^p$ in the polynomial ring. In characteristic two the determinant equals the permanent, including its multiplicities from parallel edges.

Each component of the odd-run graph is exactly such a quotient: fix the circular descent marks, group the ascent placements in every odd gap into adjacent pairs, and fix its pair in each odd gap and its exact placement in each even gap. Rotation stabilizing these choices induces an odd-order group on the odd set of binary pair choices. The edge-orbit labels are the actual words. [Component construction](necklace-holes.md#an-unconditional-matching-that-preserves-every-descent) Taking all $z_O=1$ gives one modulo two in every component. Their product is odd. Reverse complementation preserves the allowed labels, so its action on the matchings has a fixed point. The full graph is $Q_m$ modulo rotation. The commuting involutions of reversal and complementation act on its odd family of matchings; an action of a finite two-group on an odd finite set has a common fixed point.

**Prescribed labels.** Let $k$ nonincident edges of one quotient component be specified, with row endpoint set $I$ and column endpoint set $J$. The parity of the number of perfect matchings extending those particular labels equals $\det B(\mathbf1)_{I,J}$. Indeed the completions are counted by the complementary minor, and at all ones $B^{-1}=B^{\mathsf T}$ with determinant one. Jacobi's minor identity gives the claim. In particular any set of disjoint edges that forms an induced matching of odd parallel multiplicities has an odd number of completions. If a two-group preserves the specified labeled edges as a set, a completion can also preserve that symmetry.

The parity calculation concerns incidence constraints. At $n=10$, among the 729 odd-run common-hole matchings, 27 are invariant under reverse complementation and eight of the 27 pass the additional compatibility test. The weighted identity is for edge-orbit multiplicities in the quotient. For the corresponding *unquotiented* problem there is a separate characterization of direction counts occurring with positive multiplicity. [Erde](https://arxiv.org/abs/2404.03950)

## What reversal forces into a matching

Every reversal-invariant perfect matching of the full necklace graph contains **every palindromic $n$-word**. In fact, for a palindrome $w$ both necklaces $[w0],[w1]$ admit a reflection fixing its omitted site. Each has exactly one palindromic incident label. To see this, pass to primitive period $d$. For $d>1$ a second distinct reflection would yield a nontrivial rotational symmetry. Since $d$ is odd, its unique reflection fixes exactly one omission, and reversal of its incident label records reversal about that omission. The singleton case gives the same conclusion directly. Invariance of a matching forces its one chosen edge at each such necklace to be fixed by reversal. It must be the edge labeled $w$.

There is a quantitative obstruction even for the weaker common-hole matching. For any sharp simple set $S$, every compatible common-hole matching $H$ on the nonconstant necklaces satisfies

$$ |H\triangle\operatorname{rev}H|\ge 2^{1+\lceil n/4\rceil}-2. $$

Each doubled word formed from a palindromic binary word of length $n/2$ is a selected palindrome by the [paired-word theorem](../paired-words.md). There are $2^{\lceil n/4\rceil}$ of them, including the constants. Apart from those two, each has two nonconstant completed necklaces; each constant contributes one nonconstant completion. These $2^{1+\lceil n/4\rceil}-2$ necklaces are distinct because each has just one palindromic label. A compatible matching must avoid that selected label (including constant labels excluded from the simple matching graph), so every one of these necklaces sees two distinct edges in $H\triangle\operatorname{rev}H$. Counting endpoints gives the inequality.

For the loop-retained sharp set obtained by the [straight transfer](universal-straight-transfer.md) of any sharp simple set, the $2^{\lceil n/4\rceil}-2$ nonconstant paired palindromes survive because none is monotone. In either monotone orientation the same proof gives at least $2(2^{\lceil n/4\rceil}-2)$ changed labels. In particular a reversal-invariant full matching cannot certify such a transfer at any even $n\ge6$.

## Every sharp context matching breaks complementation extensively

Let $S$ attain the binary necklace bound in either convention, let $F$ be any corresponding context matching, and denote by $\bar F$ the matching obtained by complementing every edge label. Then

$$
 |F\mathbin{\triangle}\bar F|
       \ \ge\ (4-o(1))\,2^n/n^3 .
$$

The finite bound below gives at least **68,680,732** different labels at $n=40$ and **237,327,704** at $n=42$ in either convention. Every complement-invariant incidence matching therefore differs from an integrating matching on at least half these numbers of labels. The result concerns the stronger context matching; some complement-invariant common-hole matchings do pass their weaker compatibility test.

**Counting context types.** Put $M=2^{n-1}$, $u=\operatorname{prefix}(x)$, $v=\operatorname{suffix}(x)$, and $t(u)=c(u)+c(\bar u)$ modulo two. In the [context characterization](necklace-matchings.md),
$1_F(x)=1+c(u)+c(v)+b(u)$. Since the boundary correction $b$ is complement-invariant in both conventions,

$$
1_F(x)+1_F(\bar x)=t(u)+t(v)\pmod2 .
$$

Thus $B=|F\triangle\bar F|$ counts directed edges where $t$ changes. It is divisible by four: each directed crossing from zero to one is paired with its distinct complement going the same way, and the Eulerian context graph has equally many crossings in the other direction.

Write $D=|S\cap\bar S|$ and $R=|S|-D$. Both endpoints of each of the $D$ selected words whose complement is selected have $t=0$. This includes the simple constants, whose contexts have normalized color zero. Every context has at most two selected edge incidences, counting a selected constant loop twice. Hence the zero class has at least $D$ vertices. A singly selected word has at least one endpoint in the one class; otherwise the complementary word has the same membership. Only crossing words can have exactly one such endpoint, and at most $B/2$ of them are selected, since crossing words come in complementary pairs which cannot both be selected. The one class has at least $R-B/4$ vertices.

Let $a$ be the smaller class size. A uniformly random stationary shift walk of $n-1$ steps has independent uniform endpoints, because its final context consists entirely of fresh independent bits. The probability of different endpoint types is $2(a/M)(1-a/M)$. It is at most $(n-1)B/(2M)$, by counting the expected number of type changes. Thus

$$
 B\ \ge\ \frac{4a(1-a/M)}{n-1},\qquad
 a\ \ge\ \min(D,R)-B/4 .
$$

**Explicit inputs.** Write $\delta=0$ with loops retained and $\delta=1$ for the simple graph, $U=M-N(n+1)/4+\delta$, with $N(k)$ the binary necklace count. The exact maximum for a complement-invariant independent set is $M-N(n-1)+2\delta$: successive XOR differences project each complementary pair to one word, giving the odd-order loop-retained graph if $\delta=0$ or one allowed constant if $\delta=1$. Applying this to $S\cap\bar S$ gives
$R\ge r=N(n-1)-N(n+1)/4-\delta$. [Projection and exact value](linear-quotients.md)

Partition the physical words into complemented-rotation orbits. An orbit falling short of half size loses at least one and has at most $2n$ words. Hence at least $2M-2n(M-U)$ words are on perfectly alternating orbits. At even $n$ the antipode lies an even distance away on each orbit. Half of these words are selected together with their complements. Thus $D\ge M-n(M-U)$. A second bound $D\ge2(U-M+Q_2(n))$ follows by keeping one word per complementary pair and applying the [complement-disjoint extremum](complement-disjoint.md).

Let $s$ be the smaller of $r$ and the larger of the two bounds on $D$, clipped to $[0,M/2]$. When $B<4s$, the preceding inequalities imply

$$
 4BM(n-1)\ \ge\ (4s-B)(4M-4s+B).
$$

Taking the least admissible nonnegative multiple of four gives the quoted numerical bounds. Finally $r\sim 2^n/n^2$ by Burnside, whereas $M-n(M-U)\sim 2^{n-1}/n$. Thus $s\sim 2^n/n^2$. If $B$ exceeds $5\cdot2^n/n^3$ the asymptotic claim holds directly. Otherwise $s-B/4\sim s=o(M)$, and monotonicity of $a(1-a/M)$ up to $M/2$ gives the stated constant four.

The [replay program](check_matching_parity.py) checks orthogonality on the actual labeled graphs through order 14, enumerates the restricted matchings through order 10, and evaluates the distance inequalities with integers. Run `python3 investigation/check_matching_parity.py --enumerate 4 6 8 10 12 14 40 42`.
