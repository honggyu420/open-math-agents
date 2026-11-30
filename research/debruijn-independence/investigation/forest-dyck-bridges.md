# Crossing separated odd runs with a long Dyck excursion

Let $n=2h\ge18$ and $m=n+1$. The [odd-cluster cut](forest-odd-clusters.md) attains the best possible contribution of every necklace if only its strictly positive and strictly negative-suffix contexts may be recolored. The following modification changes interior contexts. Every necklace keeps or improves its former contribution.

Put $p=m-9$, an even integer larger than $m/2$. For each primitive Dyck excursion $D$ of length $p$, the six $m$-circles obtained by placing $D$ before a rotation of $001001001$ or $110110110$ each gain one word and become sharp. These are precisely the changed circles. In this statement a primitive excursion is a balanced word with strictly positive height until its return at the final letter. It has the form $1E0$ with $E$ a Dyck word.

Consequently the cut gains $3C_{h-5}$ words globally. At positive full surplus three the number of newly sharp primitive circles over the original ballot coloring is
$$
 C_h-C_{h-1}+3C_{h-5}.
$$
The negative count is identical. In either sign the proportion tends to $3/4+3/1024$. This gives an infinite family of sharp three-surplus circles that the entire class of boundary recolorings misses.

## Replacement of a balanced factor

Let $f(E)$ be the bit used for pure contexts in the odd-cluster cut: starting from a nonempty Dyck word $E$, strip the outer pair whenever the word is a single excursion with nonempty interior, and record the parity of the number of strips. Either polarity convention for this type suffices, provided it is fixed. Replacing a fully visible nonempty Dyck substring $E$ within any context by another nonempty one of the same type preserves its odd-cluster color.

Indeed a Dyck insertion has net zero and has no negative relative prefix. An occurrence of a nonempty balanced factor cannot change the minimum, or the distinction between strict and weak positivity, under such a replacement. The canonical unmatched letters and their order stay the same. The factor lies in one intervening Dyck block and that block stays nonempty. The only additional positive-candidate test is the wrapping bit of a pure final block. At the nesting depth where the substring begins, a balanced substring is a sequence of complete consecutive excursions. If there are other siblings, this sequence belongs to a forest with at least two excursions, and there is no wrap at that level either before or after substitution. Otherwise the entire local forest is replaced and its type was stipulated to agree. Propagating up to the root complements the bit at each outer unary node and stops as soon as another nonempty sibling is present. This proves type invariance. The negative-candidate test follows by reverse complementation, which preserves the type.

In particular $10$ and $1100$ are enough to represent every nonempty Dyck interior. This reduction keeps the full dependence on the exterior bits.

## A finite exterior rule

If a context of length $m-2$ contains a primitive excursion $D$ of length $p$, write it as $aDb$. Here $|a|+|b|=7$. Flip the old color if the string $a*b$ is in the [42-entry table](forest-bridge-nine.txt). Leave other colors at their old values. Take the resulting directed cut. There is never an ambiguity: a complete primitive excursion is a matched opening up to its own closing in the parenthesis matching. Two such intervals cannot cross, and distinct equal lengths cannot nest. Thus two length-$p$ intervals in any full circle with $p>m/2$ are impossible. Equivalently, lift a circular word periodically and use the usual stack matching within each proposed excursion. These local matches are consistent, including across the arbitrary linear cut. Every circle containing $D$ is therefore primitive, since a nontrivial rotation symmetry would give a second occurrence.

A changed context or one of its adjacent contexts contains the complete interior $E$ of $D=1E0$. At most one endpoint of $D$ can have fallen outside its neighbor. This lets us verify the entire rule by replacing $E$ with its representative. Read a circle from the start of its unique $D$, so it is $Dz$ for a nine-bit exterior $z$. The contexts that can be flipped are exactly those containing the distinguished $D$ and matching the table. On the two endpoints of any edge with a flipped context, both old colors are preserved by the replacement lemma. The pattern of flips depends only on the slot relative to the distinguished interval and the bits outside it. All other edges have zero change in their agreement count. Consequently the change over the full circle equals the change in the finite model $1E_00z$, where $E_0$ is the representative and the notation denotes $1$, then $E_0$, then $0$, then $z$. Treat this occurrence as distinguished in the finite test; its length need not exceed half the test circle.

Here is the whole finite calculation. For each of the two representatives and $2^9$ exteriors, read the old colors at every circular context, flip precisely the table entries at the distinguished interval, and subtract the two counts of equal neighboring colors. The difference is two on exactly
$$
 001001001,\quad010010010,\quad100100100,\quad
 110110110,\quad101101101,\quad011011011
$$
and zero otherwise. The [checker](forest-bridge-check.py) performs this direct enumeration without a solver. Optional whole-graph verification uses the actual lengths and detects the excursions from the words themselves.

For a positive target, the three unmatched ones are separated by nonempty blocks in the exterior rotations and across the inserted excursion. One can see this directly on $110110110$: each consecutive $110$ contains a surplus one and a matched $10$. A change of starting point of this periodic exterior just inserts $D$ elsewhere into the same circle; a balanced insertion cannot disturb any existing matches. Reverse complementation covers the negative targets. Thus the initial odd-cluster score has three equal arcs on every target. The new count is one. Each choice of $D$ gives six distinct circles since the long excursion is their unique common alignment. There are $C_{p/2-1}=C_{h-5}$ choices. Summing the individual gains over all circles counts each selected word twice, proving the stated total.
