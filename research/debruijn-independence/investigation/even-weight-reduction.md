# An exact criterion using only words of even Hamming weight

Let $n\ge2$ be even, $m=n+1$, and let $\delta=1$ for the simple graph and $\delta=0$ when loops forbid both constant words. Put $D_t=\#\{A\subseteq\{1,\ldots,n\}:|A|=t,\ \sum_{a\in A}a\equiv0\pmod m\}$. The conjectured independence number is $U=2^{n-1}-N(m)/4+\delta$, where $N(m)$ is the total number of binary rotation necklaces.

Only even-weight memberships need to be constructed. Take any set $E$ of even-weight words independent under the chosen convention. There are no shifts between distinct even weights, so the choices within each weight are independent constraints. Write $\rho$ for ordinary rotation. For an odd-weight word $w=buc$ with first bit $b$ and last bit $c$, define

$$
F_E(w)=\mathbf1\{(1-c)bu\in E\ \text{or}\ uc(1-b)\in E\}.
$$

Those are its two neighbors of even weight. The other two neighbors are ordinary rotations. On each rotation orbit of weight $t$ odd, list in cyclic order the positions with $F_E=1$. Count the changes in the parity of their positions, including the return to the beginning. An empty list contributes zero. Let $V_t(E)$ sum this count over the weight-$t$ orbits. Their primitive lengths are even: if an orbit had odd length $d\mid n$, the repetition count $n/d$ would be even and so would the weight.

**Exact reduction.** For either loop convention the following conditions are necessary and sufficient for the necklace bound to be attained. There exists an independent $E$ as above such that

$$
|E\cap\{|w|=s\}|=\frac{\binom ns-D_s}{2}+\delta\quad(s\text{ even}),
\qquad
V_t(E)\le D_t+2\delta\quad(t\text{ odd}).
$$

Here $|w|$ inside a weight condition denotes Hamming weight. Whenever all the inequalities hold, they are all equalities. Every odd slice can then be filled by alternating along paths, and the resulting full set attains $U$. The choice of $E$ is the remaining existence problem at general $n$.

**Proof.** Delete the forbidden vertices $F_E=1$ from each odd-weight rotation orbit of primitive length $d$. On an unbroken cycle choose either alternating phase, contributing $d/2$. Otherwise successive forbidden vertices at circular distance $a$ leave a path of $a-1$ free vertices. Its maximum contribution is $\lceil(a-1)/2\rceil=(a-\mathbf1_{a\text{ odd}})/2$. Summing uses the fact that $d$ is even, so its cyclic indexing has a consistent position parity. The conditional maximum at each odd weight, independently of all other odd weights, is therefore $(\binom nt-V_t(E))/2$.

In any sharp full set the layer counts $C_t$ satisfy $C_0=\delta$ and $2(C_t+C_{t-1})=\binom mt-N(m,t)$, by summing over the completed weight-$t$ necklaces. Also $D_0=1$ and $D_t+D_{t-1}=N(m,t)$. For the latter identity apply the root-of-unity filter to subsets of residues $0,\ldots,m-1$. Removing the optional zero residue multiplies the generating polynomial of the $D_t$ by $1+z$ to restore that residue. At the character indexed by $j$, the polynomial for all residues is $(1+z^{m/g})^g$, where $g=\gcd(j,m)$ and $m/g$ is odd. Its degree-$t$ coefficient also counts weight-$t$ words fixed by rotation by $j$. Averaging gives the identity. Pascal's formula and induction give

$$ C_t=\frac{\binom nt-D_t}{2}+(-1)^t\delta. $$

These numbers sum to $U$ even without assuming existence of a sharp set: pair adjacent counts on the completed positive even weights, leaving the singleton at zero. Complementation pairs the even and odd necklaces. Thus the stated budgets suffice to reach $U$, and any slack in one budget would exceed the known upper bound. Conversely a sharp set already maximizes each odd slice conditional on its even words. The conditional capacity gives exactly the stated budgets. [Layer-count recurrence](../loop-transfer.md) · [Zero-sum identity](gap-permutation.md)

In particular there is an exact optimization formula without prescribing counts:

$$
2\alpha(n)=2^{n-1}+\max_E\left(2|E|-\sum_{t\text{ odd}}V_t(E)\right).
$$

The maximum is over independent even-word selections with the chosen loop convention. This formula makes no assumption of equality in the conjecture.

**Rigidity at equality.** At $n\ge4$ every odd-weight orbit must have at least one forbidden word, and every nonempty surviving path has odd length. Otherwise there would be two different maximum fillings of an even path or an unbroken cycle. The [unique-continuation and orientation theorems](alternating-orientation.md) rule this out, even for the alternating pair. Consequently every odd distance between consecutive forbidden positions is exactly one. The budget at equality can thus also be read as the number of directed rotations $w\mapsto\rho w$ for which both endpoints are forbidden.

[Integer-only reconstruction and budget checks](check_even_weights.py)
