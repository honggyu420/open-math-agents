# The exact cost of flipping odd-order Fourier colors by Hamming weight

Let $m\ge5$ be odd. Regard each binary $m$-word as an arrow from its $(m-1)$-letter prefix to its suffix. A two-coloring $c$ of the shorter words gives an independent set by selecting every arrow from color 0 to color 1. The ordinary odd-order Fourier coloring selects $B_m=(2^m-N(m))/2$ words, where $N(m)$ counts binary rotation necklaces. A necklace of primitive period $d$ contributes $(d-1)/2$ words. In the simple graph, which deletes the two constant self-loops, the unrestricted maximum is $B_m+1$. [Odd-order construction and bounds](../odd-proof.md)

Change the coloring to $c_g(u)=c(u)\mathbin\oplus g(|u|)$, where $|u|$ is the Hamming weight and $g$ is any binary function on $0,\ldots,m-1$. Among these colorings for which **both constant words can be added to the cut without deleting a selected word**, the largest cut has size
$$
B_m-(m-3).
$$
A single switch at weight two attains it. Even if deletions are allowed before adjoining the constants, this class cannot give the complement symmetry needed for the projection to even order.

## The change on each necklace

This calculation works for any initial coloring sharp on each necklace. Write $D$ for a nonconstant necklace of weight $k$ and period $d$. List its context colors $c_j$ in rotation order, with $c_j$ assigned to the context that omits bit $w_j$ and begins at $w_{j+1}$. Indices are cyclic modulo $d$. The cut counts the $0\to1$ transitions in this list, hence half its color changes. Sharpness means exactly one adjacent pair of colors is equal. Call its edge $e_D$.

The context at $j$ has weight $k-w_j$. If $g(k)=g(k-1)$ then the number of color changes is preserved. At a switch $g(k)\ne g(k-1)$, an edge changes its agreement status precisely when $w_j\ne w_{j+1}$. Write $r_D$ for the number of runs of ones in **one primitive period**. Exactly $2r_D$ edges change status. Every previously unequal such edge becomes equal, while $e_D$ changes in the other direction if it is among them. The loss of selected words on $D$ is therefore
$$
r_D-\mathbf1\{e_D\text{ joins unequal bits}\}.
$$
Summing $r_D$ over the weight-$k$ necklaces counts all $m$-words beginning with $01$, because each $01$ in the primitive period gives one distinct rotation beginning with $01$. Thus a switch at $k$ costs $\binom{m-2}{k-1}$ minus the number of weight-$k$ necklaces whose equal-color edge joins unequal bits. Costs of different switches add, and each necklace loss is nonnegative.

## Which switches permit both constants?

Put $\zeta=\exp(i\pi(1-1/m))$. The Fourier color of $u=u_1\cdots u_{m-1}$ is 1 at positive scores and 0 at negative scores for $\operatorname{Im}\sum_{j=1}^{m-1}u_j\zeta^j$. At zero scores use any choices giving a sharp cut, as in the odd-order construction.

The word $10^{m-1}$ enters the constant zero context from a context of positive score. The word $0^{m-1}1$ leaves it for a context of negative score. These two outer contexts both have weight one. When $g(1)=0$ neither neighbor is selected. When $g(1)=1$ exactly one is selected, regardless of the color at the constant context. Complementing these contexts reverses their strict scores, since the sum of all the sine coefficients is zero. The constant one word is accordingly safe exactly when $g(m-2)=1$. To add both constants without deletions there must be a switch at some $2\le k\le m-2$.

**Endpoint switches.** Take $k=2$, with ones at $a,b$ modulo $m$. Their amplitude is $Z=\zeta^a+\zeta^b\ne0$. The unique omitted position at which $\zeta^{-j}Z$ is real is $j_0=(a+b)/2\pmod m$. The samples on either side of $j_0$ have opposite strict imaginary signs. Thus the unique equal-color edge touches $j_0$ for either tie color there. The position $j_0$ is unmarked, and its two neighbors are either both marked or both unmarked by symmetry about $j_0$. Exactly one necklace has both marked, the necklace with marks two places apart. The switch formula gives $(m-2)-1=m-3$. For $k=m-2$, taking the two zero positions as marks negates the amplitude and gives the same count.

**Interior switches.** Suppose $3\le k\le m-3$. There are $(k-1)(m-k-1)/2$ full-period weight-$k$ necklaces with exactly two runs of ones. Choose ordered positive lengths for the two runs of each bit, then divide by the two choices of starting one-run. A proper repetition would repeat the primitive period twice, impossible for odd $m$. Each such necklace loses at least one. Their number is at least $m-4$, since $(k-1)(m-k-1)-2(m-4)=(k-3)(m-k-3)\ge0$.

There is also a full-period three-run necklace with one-run lengths $(k-2,1,1)$ and zero-run lengths $(m-k-2,1,1)$ in the same cyclic order. A proper repetition would be threefold and require both triples to be constant, which would give $m=6$. This necklace loses at least two more. Thus every interior switch costs at least $m-2$. Taking $g(t)=\mathbf1\{t\ge2\}$ proves the stated optimum, including $m=5$ where there are only endpoint switches.

## Consequence for projection

Lempel's difference map takes an $m$-word to its $m-1$ successive bitwise differences modulo two. A proposed route to the even conjecture needs a maximum odd-order simple-graph set closed under bitwise complementation except for the two alternating words, of which exactly one is selected. Such a set contains both constants. It must contain one to exceed $B_m$, and closure supplies the other. Its total deficit over the nonconstant necklaces is therefore one relative to their sharp counts. Bitwise complementation pairs distinct necklaces, since $m$ is odd, and pairs their deficits except on the two necklaces containing the alternating words. Those two have weights $(m-1)/2$ and $(m+1)/2$. [Projection criterion](../README.md#what-remains-open)

A switch in $[2,m-2]$ costs at least $m-3>1$ before any deletions. Without such a switch, $g(1)=g(m-2)$, so adding both constants forces a deletion from a necklace of weight one or $m-1$. For $m\ge5$ this already puts a deficit outside the two alternating-word necklaces. Hence no subset of a weight-rephased Fourier cut, augmented by the two constants, gives the required odd maximum. More general context-dependent changes remain possible.

## Finite check

Run the following Python from the repository root. It enumerates every mask $g$, tests the four distinct nonconstant neighbors directly, and counts the actual selected words. The three orders are prime, so the only zero-amplitude necklaces are the two constants and every other zero-score tie may take color 0. The reported minimum losses are $2,4,8$.

```python
from debruijn_odd import sine_weights

for m in (5, 7, 11):
    coeff, tol = sine_weights(m, 2)
    scores = [0]
    for a in coeff:
        scores = [s + bit * a for s in scores for bit in (0, 1)]
    base = [int(s > tol) for s in scores]
    size = 1 << m
    ctx_mask = size // 2 - 1
    neighbors = (1, size // 2, size - 2, size // 2 - 1)
    weights = [bin(u).count("1") for u in range(size // 2)]
    best = 0
    for flips in range(size):
        color = [b ^ ((flips >> k) & 1) for b, k in zip(base, weights)]

        def selected(w):
            return color[w >> 1] == 0 and color[w & ctx_mask] == 1

        if not any(selected(w) for w in neighbors):
            best = max(best, sum(map(selected, range(size))))
    baseline = (size - 2) * (m - 1) // (2 * m)
    print(m, baseline - best)
```
