# Gluing two fixed outer halves at the middle Hamming weight

Let $n=2h$ and $m=n+1$. Fix any independent set $L$ among the binary $n$-words of weight below $h$ and, independently, a set $H$ independent among the words of weight above $h$. Write $S=L\cup H$. A shift changes weight by at most one, so $S$ is independent. The fixed outer choices have an exact completion formula in either loop convention.

**Conditional independence number.** On each ordinary rotation cycle of balanced $n$-words, mark the positions adjacent to a word of $S$. If there are marks, count the odd cyclic distances between consecutive marks. Count zero for an unmarked cycle. Let $V(S)$ be the sum of these counts over the cycles. The largest independent set agreeing with $S$ outside the middle is of size
$$
|L|+|H|+\tfrac12\bigl(\tbinom nh-V(S)\bigr).
$$
Indeed, a shift between two balanced words must append the bit it removes, so it is an ordinary rotation. Each rotation cycle has even primitive length $d$, because the primitive block is balanced. If unmarked it contributes $d/2$. Between marks at distance $g$ there is a path on $g-1$ available vertices with capacity $\lceil(g-1)/2\rceil=\lfloor g/2\rfloor$. This includes consecutive marks and the single-mark case $g=d$. Summing gives the formula. Equivalently, $V$ counts the changes in rotation parity when only the marked positions are read.

The number of maximizing middle fillings is also explicit. Each unmarked cycle gives two choices. A path on $2t+1$ vertices forces its two ends and every second vertex between them. A path on $2t$ vertices gives $t+1$ choices, since choosing $t$ nonconsecutive positions is equivalent to choosing $t$ of $t+1$ positions after removing the compulsory spaces. Multiply these counts over components.

Maximizing the displayed expression over independent $L,H$ gives the unrestricted independence number. Setting $H=J(L)$ for reverse complementation $J$ and maximizing over $L$ gives the exact maximum under that symmetry. In fact a symmetric maximizing middle always exists for these mirrored halves. Color balanced words by a rotation parity $P$ invariant under $J$, as constructed below. On each even path or unmarked cycle select parity 1, and on odd paths take the unique maximum. Reverse complementation preserves this prescription. In coordinates $y=z\oplus P$, where $z$ denotes membership, this is the least maximum. More generally all conditionally maximum fillings form a distributive lattice. On each balanced edge the forbidden pair $z_u=z_v=1$ becomes an inequality between the $y$ values; a forbidden vertex gives a pin. Feasible fillings are therefore closed under coordinatewise minimum and maximum. The count $\sum z$ is affine in $y$, so the counts of the minimum and maximum of two fillings sum to the original two counts. For two maximizing fillings both new ones maximize as well.

## A sharp set is determined across isolated unknown weights

**Unique continuation.** At every even order $n\ge4$, two independent sets attaining the necklace bound in the same loop convention are identical if they agree outside a collection of Hamming weights containing no consecutive integers. In particular, all even-weight memberships determine the entire sharp set, as do all odd-weight memberships. This also holds for the simple graph at $n=2$. The loop-retained graph at $n=2$ has the two sharp sets $\{01\}$ and $\{10\}$ with identical even-weight memberships.

To prove this, compare the two sharp patterns around a nonconstant completed $m$-necklace. Each has exactly one equal-membership edge. If the two edges differ, the disagreements form a single consecutive arc, since agreement flips at those two edges only. Membership alternates within the arc, and its length is even because the two patterns have equal cardinality. Pair its successive vertices along the arc. Each changed vertex is paired exactly once in each of its two completed necklaces. The constants agree by the convention. [Necklace pairing argument](rail-rigidity.md)

A changed word of weight $t$ has its two partners in the same weight $t$, since its neighbors' weights differ by at most one and the unknown weights are isolated. Every same-weight shift is a rotation. On a rotation orbit of primitive period greater than two the preceding and succeeding rotations are distinct, and the two pairing edges cannot coincide. Indeed, a directed shift from $w$ to its left rotation passes between consecutive omission positions only in the completion obtained by adjoining the first bit of $w$. Such a pair cannot occur in reverse order unless two rotations return $w$. Thus both rotation neighbors must change. Moreover, their two edges must belong to the different completed weights $t,t+1$, so the two successive bits rotated off at those edges must differ. Propagating around the orbit forces every pair of consecutive bits to differ, which gives period two, a contradiction. The only nonconstant period-two orbit is the alternating pair. Its two words lie on the same completed necklace, so a disagreement on one entails exchanging both.

It remains to exclude that exchange. Put $A_k=(01)^k0^{n-2k}$ and $B_k=\operatorname{rev}(A_k)$. For every sharp set and $n\ge4$, at least one of $A_{h-1},B_{h-1}$ is selected. In the simple convention this follows by descending the even arcs between their omission positions to the required word $A_0=B_0=0^n$. In the loop-retained convention the two weight-one neighbors of $0^n$ are mutually adjacent and exactly one is selected. The same even-arc argument propagates this orientation up the layers. Now $A_{h-1}$ neighbors $B_h$ and $B_{h-1}$ neighbors $A_h$. Thus the fixed off-middle memberships forbid at least one of the two alternating words, excluding an exchange. At $n=2$ the two required constants already determine the sharp simple set. [Alternating-orientation proof](alternating-orientation.md)

Consequently, **every sharp center for mirrored outer data is already reverse-complement-invariant**. Reverse complementation preserves the outer data and has to give the same unique completion. At the exceptional loop-retained order two it fixes each alternating word individually.

There is also a local test on forbidden positions. At $n\ge4$ every balanced rotation orbit in a sharp instance has a forbidden position, since an unmarked cycle has two maximum checkerboards. Every nonempty path left after deletion has odd length in vertices, by uniqueness of its maximum filling. Thus every odd distance between consecutive forbidden positions equals one. In a sharp instance $V$ simply counts the directed rotations with both ends forbidden.

### A target for symmetric sharpness

Let $D_k$ count the $k$-subsets of $\{1,\ldots,n\}$ whose sum is zero modulo $m$. Write $A_k$ for the number of selected words of weight $k$. On a sharp nonconstant completed weight-$k$ family,
$$
A_{k-1}+A_k=\tfrac12\bigl(\tbinom mk-N(m,k)\bigr),
$$
because it partitions all words of weights $k-1,k$ into odd cycles, each with one unselected-unselected edge. The identity $D_{k-1}+D_k=N(m,k)$ and Pascal's formula give
$$
A_k=\tfrac12\bigl(\tbinom nk-D_k\bigr)+(-1)^k A_0
$$
inductively from $D_0=1$. Here $A_0=1$ for a sharp simple set and $0$ with loops retained. [Proof of the zero-sum identity](gap-permutation.md) · [Necklace upper bound](../README.md#why-the-upper-bound-certifies-optimality)

Suppose $L$ has these weight counts through $h-1$. With $H=J(L)$, sharpness is equivalent to the single test
$$
V(L\cup J(L))=D_h-2(-1)^h A_0.
$$
The left side determines the maximum feasible $A_h$ by the capacity formula. At equality the recurrence now holds at $k=h$, and reflection supplies the remaining weight equations. Each family then attains its upper bound as a sum, forcing every constituent necklace to attain its own bound. The converse follows by the same recurrence. The existence of such an $L$ at every order remains open.

## Where a sharp completion can fail

Prescribe outer data sharp on all completed weights outside $\{h,h+1\}$, with the required constant memberships. A nonconstant $m$-necklace is sharp when selected $n$-windows alternate around the primitive cycle except for one edge with two unselected endpoints.

**Middle gluing theorem.** The outer assignments extend to a sharp set if and only if each of the two middle necklace families passes a local parity test and a directed implication graph has no path from a forced one to a forced zero. Every implication between balanced words joins ordinary rotations of the same $n$-word. Thus each balanced rotation orbit can be solved independently. After one change of Boolean coordinates, the full set of middle completions is closed under coordinatewise minimum and maximum. The construction needs $O(\binom nh)$ word operations after the outer checks, given the two middle necklace lists in rotation order.

If the upper outer assignment is the reverse complement of the lower, **a sharp middle completion exists exactly when a reverse-complement-invariant one does**. The least solution in the coordinates below always has that symmetry. The choice of outer assignments still matters.

## The local parity and phase tests

On a weight-$h$ circular $m$-word, the omission positions bearing a 1 give windows of weight $h-1$ whose memberships are already prescribed. The other windows are balanced. On a weight-$(h+1)$ necklace the prescribed windows instead omit a 0. Work over one primitive period $d$. The omitted bit is determined by the window and the completed weight, so the windows in this period are distinct. Both kinds of bit occur in each necklace.

Split the period into intervals between consecutive prescribed positions. If there is just one such position, the interval returns to it after $d$ steps. For an interval with $t$ edges and endpoint memberships $p,q$ define
$$
e=p\mathbin\oplus q\mathbin\oplus(t\bmod2).
$$
Alternating across each edge would end at $p\oplus(t\bmod 2)$. Thus $e$ gives the parity of the number of equal-membership edges in this interval. A sharp cycle has exactly one such edge, so **the sum of $e$ over the intervals must equal one as an integer**.

Write $z_j$ for membership at step $j$ of an interval and put
$$
l_j=z_j\mathbin\oplus p\mathbin\oplus(j\bmod2),\qquad 0\le j\le t .
$$
The endpoints are $l_0=0$ and $l_t=e$. Impose $l_j\le l_{j+1}$ throughout, with equality required whenever $j\not\equiv p\pmod 2$. An alternating edge keeps $l$ constant. At a strict increase, its old and new memberships are both $p\oplus(j\bmod 2)=0$. Conversely, a single defect between two zeros produces precisely such an increase. If the parity sums pass, these constraints therefore describe exactly all sharp patterns, including intervals with no interior positions.

## One rotation parity eliminates all negations

Choose a bit $P(w)$ for each balanced $n$-word that flips at each ordinary rotation. This is possible because a primitive block of a balanced word has as many zeroes as ones and hence even length. Set
$$
y(w)=z(w)\mathbin\oplus P(w).
$$
Two consecutive interior positions of the same interval omit identical bits. The corresponding balanced windows are one left rotation apart, so $P$ flips between them. It follows that $P(w_j)\oplus p\oplus(j\bmod2)$ is constant within the interval's interior. There the variables $l_j$ are either all given by $y(w_j)$ or all by $1-y(w_j)$. In the latter case reverse the inequalities. The endpoint constants give only forced values or immediate contradictions. This leaves inequalities $y(u)\le y(v)$, encoded as implications $u\to v$, and pins.

Adjoin constant nodes 1 and 0, with edges $1\to u$ for a positive pin and $u\to0$ for a negative pin. An assignment exists precisely when 0 is unreachable from 1. Assigning one to exactly the reachable vertices gives the least solution. Each inequality and pin is closed under coordinatewise minimum and maximum, proving the lattice assertion. The only necklace lists used have weights $h$ and $h+1$, containing $2\binom{n+1}{h}<4\binom nh$ total positions. Each interval costs linear time in its length.

The implications within each ordinary balanced rotation cycle join adjacent positions only. Consequently completions can also be counted orbit by orbit. For positions $i,i+1$ of a cycle use the binary $2\times2$ matrix whose $(a,b)$ entry permits $y_i=a,y_{i+1}=b$ precisely when they satisfy the local inequalities and pins. The trace of the ordered matrix product counts the valid assignments on that cycle. Multiply these counts over the cycles.

## Mirrored outer data

Write $J$ for reverse complementation and $R$ for left rotation. The parity $P$ can be chosen so that $P(Jw)=P(w)$. For two distinct rotation orbits exchanged by $J$, choose one phase and transport it to the other. This respects alternation since $JR=R^{-1}J$. If the orbit of $w$ is its own partner, write $Jw=R^a w$ and let $d$ be its even primitive period. In positions modulo $d$ this identity gives $w_j=1-w_{a-1-j}$. An odd $a$ would make $2j=a-1\pmod d$ solvable, forcing a bit to equal its complement. Thus $a$ is even and both choices of phase on this orbit are already $J$-invariant.

With mirrored outer data, $J$ preserves both feasibility and coordinatewise order in $y$. It fixes the least feasible element. Equivalently, from any feasible $y$ the coordinatewise minimum of $y$ and $y\circ J$ is an invariant feasible assignment. Within a self-partner orbit of period $d$, the position reflection $i\mapsto a-i$ has two fixed positions and its quotient is a path of $d/2$ edges.

## Checks

The [checker](check_middle_gluing.py) discards all middle memberships in its inputs, calculates the capacity, variation and number of maximizing fillings, independently reconstructs the least solution by reachability, and passes sharp results to the [count and successor verifier](../verification/even_certificates.py). Example commands from the repository root are

```sh
python3 investigation/check_middle_gluing.py 12 certificates/binary-12-sparse16.bits --upper certificates/binary-12-projection.bits
python3 investigation/check_middle_gluing.py 14 certificates/looped-14.bits --loops-retained
python3 investigation/check_middle_gluing.py 8 certificates/binary-8-sparse16.bits --mirror
python3 investigation/check_middle_gluing.py 10 certificates/binary-10-projection.bits --mirror
```

The first three give 1,891, 7,644 and 114 selected words, respectively, each with a unique middle filling. The last gives exactly 458 of the required 466, with variation 40 against a target of 24. A contradiction already appears at the single balanced word `1001001110`. Prefix it by 0 or 1 to get the two completed circles, and index omissions from that initial bit as position zero. In `01001001110`, the given lower half marks omissions 7 and 8 both unselected. This locates the unique defect and forces selection at omission zero. In `11001001110`, the reflected upper half marks omissions 2 and 3 both unselected, which forces omission zero to be unselected.

Applied with `--mirror` to the [order-20 reflected certificate](../certificates/binary-20-reflected.bits), the checker reconstructs all 184,756 center bits uniquely from the lower outer data. It finds variation 8,794 and verifies all shifts of the resulting 499,319-member set.
