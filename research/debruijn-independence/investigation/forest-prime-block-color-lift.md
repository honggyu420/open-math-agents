# An exact smaller-order criterion for prime block counts

Let $q$ be an odd prime, $p\ge3$ odd, and regard a binary circle of length $pq$ as $q$ consecutive length-$p$ blocks. At block $j$ seek a bit $c_j$ depending only on the other $q-1$ blocks in order, with the additional requirement that the last binary letter of the preceding block $j-1$ may be ignored. The same color function is used at every block. Require that on every circular array of block letters the colors alternate except at one edge per primitive block period.

**Equivalence.** Such a coloring exists if and only if the binary loop-retained even de Bruijn necklace bound is attained at order $q-1$.

**Application.** Whenever that smaller order is sharp, every rotation-invariant family with a synchronized length-$p$ block alignment has a single independent set sharp on every constituent circle. Here synchronization means that eligible physical completions within two bit changes have the same alignment. No block endpoint needs to be fixed. In particular, for $q\ge5$ every descent-mask center of primitive period $p$ and every radius-$\lfloor(q-5)/4\rfloor$ binary Hamming ball about each of its lifts, over *every* such center, can be saturated simultaneously. The radius increases to $\lfloor(2q-5)/4\rfloor$ when all centers have the same number of descents per block. This includes one center with all physical rotations. For example, the verified binary sharp cut at order 16 gives these conclusions for $q=17$ and every odd $p\ge3$. [Verified order-16 bitmap](../certificates/looped-16.bits) · [Other certified orders](../README.md)

## Reducing to binary context colors

A sharp loop-retained independent set at order $q-1$ is contained in the upward cut of a coloring of the length-$q-2$ binary contexts. Color a context 1 if it occurs as the suffix of a selected word, and 0 otherwise. A selected word's prefix cannot be the suffix of any selected word by independence, including loops. The upward cut is independent, so contains exactly the same words by maximality. Read this color $d_j$ on the $q-2$ consecutive bits immediately following $j$ on a $q$-circle. A primitive period $e$ has $(e-1)/2$ upward transitions and the same number of downward transitions, hence exactly one equal pair among its $e$ edges.

Conversely, if such a $q-2$ context coloring has one equal edge per primitive period on every binary $q$-circle, its upward cut is independent and saturates every nonconstant necklace, as well as the zero loop-retained upper contribution from the constants. It therefore attains the full loop-retained necklace bound at order $q-1$. Now suppose the claimed coloring $c_j$ exists on all $p$-block circles. Hold the first $p-1$ bits of each block fixed to the same string in every block, and vary only the final bits. Its insensitivity to the preceding block's final bit and the omission of the current block make it a binary $q-2$ context coloring on those final bits, proving necessity.

## Lifting the smaller coloring

Encode the first $p-1$ bits of block $j$ by an integer $a_j$, and write $\beta_j$ for its final bit. Put $\theta=\pi-\pi/q$, $\zeta=\exp(i\theta)$ and

$$
 A_j=\sum_{k=0}^{q-1} a_{j+k}\zeta^k .
$$

Use the sign of $\operatorname{Im}A_j$ for $c_j$, positive corresponding to 1. On an exact tie take the binary context color $d_j$ of $\beta_{j+1},\ldots,\beta_{j+q-2}$. The imaginary sum ignores $a_j$, and the final-bit part omits both $\beta_j$ and $\beta_{j-1}$. This gives precisely the required information restriction.

As $q$ is prime, $\zeta$ is a primitive $q$th root and its minimal polynomial over the rationals is $1+x+\cdots+x^{q-1}$. Thus $A_j=0$ exactly when all the $a$'s are equal. In that case the block period is the final-bit period, and all $c_j=d_j$ have the required property. Otherwise the circle has primitive period $q$ and $A_j=\zeta^{-j}A_0\ne0$. The signs of its imaginary parts alternate except for one equal pair. Indeed the arguments of $(-1)^j A_j$ sample a semicircle in steps of $\pi/q$, so their signs cross exactly once on a full $q$-step interval. If one sampled imaginary part is zero, both its neighbors have opposite, nonzero signs. Either value at this unique tie gives the required pattern. This proves sufficiency.

## Verifying the physical binary shift

Within block $j$ use $c_j$ alternating with the offset parity, and change its last site's provisional 1 to 0 whenever $c_j=c_{j+1}=1$. In a sharp block period this turns the sole potential $11$ into a neighboring $00$ when necessary, leaving exactly one $00$ per physical primitive period. Synchronization ensures every rotational symmetry respects the block lattice.

At an interior omitted site, the value uses just the other blocks. At a last omitted site, the extra input $c_{j+1}$ ignores its preceding block's last bit, which is the omitted bit. Thus the value is a function of the word on the synchronized domain. For two consecutive omissions at sites in the same block, their outside inputs agree so the provisional bits are opposite. At a block boundary the $c_{j+1}$ used by the old last position is exactly the color at the new first position, because its definition ignores both sites in question. If both provisional bits were 1, the correction removes the former. Every binary shift is covered. Unassigned words are set to zero. No constant or one-bit-from-constant circle can have such an alignment, since it is within two bits of its own one-step rotation.

For the given neighborhood application, if two lifted circles lie within two binary bits, their candidate center masks differ at no more than $4h+4$ descent bonds for binary radius $h$. Different physical $p$-periodic masks differ on at least $q$ bonds, or $2q$ if they have equal numbers of descents per block. The displayed radii keep the candidate centers identical. Their common distinguished marked bond modulo $p$ specifies the same alignment. The coloring above then handles every projected period and every decoration. [Typical neighborhoods without the smaller-order hypothesis](forest-typical-repeated-neighborhoods.md)

The [exact checker](check_prime_block_color_lift.py) exhausts all 512 block arrays at $p=q=3$ and all 32,768 at $p=3,q=5$. At $q=17$ it reads the verified order-16 cut and tests 2,048 larger arrays, half with constant primary track to force the smaller-order tie rule. Each array test checks its number of equal edges and the additional omission invariance.
