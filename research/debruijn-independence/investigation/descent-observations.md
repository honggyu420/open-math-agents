# How much extra information must a descent-mask construction use?

Let n be even, m=n+1, and let U be the simple binary necklace upper bound. For a linear word x record all positions of 10. On a circular mask of primitive period p dividing m, write q=m/p and let L be the product of (g−1) over the intermark gaps in one primitive block. Write N_L(q) for the number of q-letter necklaces over an alphabet of size L. Sum over the rotation classes of repeated nonempty descent masks to define
\[
 \Delta(m)=\tfrac14\sum_D\bigl(L^q-N_L(q)\bigr).
\]
The [original descent obstruction](descent-quotient.md) proves the upper bound U−Δ when a word's membership is determined by its nonempty linear descent mask.

**The same upper bound holds if the rule can also read the exact Hamming weight of the word.** Alternatively, with the descent mask, allow the rule to read any two consecutive symbols at a fixed position of its choice, the same position for all words of the given length. The upper bound U−Δ again holds. These are separate results. In each case monochrome and other monotone words may use any rule. At orders 32 and 34 the descent certificates attain the bounds, so the best possible sizes in these enlarged classes are exactly **2,082,402,101** and **8,344,501,030**.

The argument only needs one repeated omission value, even if all other positions can distinguish the decorations. Let a binary lift of a mask have primitive period pe, with e dividing q. Suppose its e omissions at i,i+p,…,i+(e−1)p all have the same membership. Each of the e arcs from one of these sites to the next has odd length p and equal endpoint values. It therefore contains at least one edge with equal membership values. Since the lift is nonconstant and an independent set has no 11 edge, at least e edges of the period have two zero endpoints. Its number of selections is at most e(p−1)/2. Compared with the unrestricted (pe−1)/2, the loss is at least (e−1)/2. The word seen at a site has a nonempty visible descent mask, since there are at least three marks on a repetition. The visible masks at the e sites above are identical.

For the weight observation, choose i to be a marked bond's first site. All omitted letters are one. The window weights are therefore equal on every copy. For the consecutive-bit observation, choose i so those two observed positions coincide with the two letters of a marked bond. They always read 10. Summing (e−1)/2 over all decorated necklaces of this mask gives (L^q−N_L(q))/2: the sum of their primitive periods e equals L^q. Finally divide by two because each linear word has two circular completions. This proves the assertions without assuming any global assignment attains the bound.

## Even bounded substring counts leave the leading obstruction intact

Fix k≥1. In addition to every visible descent position, reveal the full histogram of every consecutive substring of lengths 1 through k, and both the first and last k−1 bits of the linear word. Allow an arbitrary decoder of these data. Along m=3p for primes p tending to infinity, every independent set of this type still loses at least
\[
 (1-o(1))\Delta(3p)\sim\frac{\lambda^{3p}}{6p}
\]
from U, where λ≈1.476489 is the rate in the [arithmetic deficit calculation](descent-quotient.md#counting-the-obstruction-without-enumerating-masks). The asymptotic is for this lower bound on the loss. It does not require existence of a descent solution at every order.

To see this, any circular occurrence of a fixed (2k−1)-letter string gives complete local information about removing its center site: a linear window's substring histogram of length t≤k drops exactly the t circular occurrences containing the omitted site. Its first and last k−1 bits can be read off the same string. If all e copies of some site have identical such neighborhoods, its e memberships coincide and the preceding loss applies. In particular this happens for every decoration of a circular descent block containing k successive gaps of length two. Those marks force a contiguous alternating binary string of length at least 2k.

It remains to show that blocks without such a run carry only an exponentially smaller contribution. Put
\[
 F(z)=\sum_{g\ge2}(g-1)^3 z^g
\]
and let x∈(0,1) solve F(x)=1, so λ³=1/x. A list of k gaps whose entries are not all two has total generating function F(z)^k−z^{2k}. At x this is strictly less than one. Choose a fixed y with x<y<1 for which it is still less than one. Every ordered list avoiding k consecutive twos consists of such k-tuples followed by fewer than k residual gaps. Its weighted count at total length p is consequently bounded by
\[
 y^{-p}\frac{\sum_{j=0}^{k-1}F(y)^j}{1-F(y)^k+y^{2k}}.
\]
Each period-p mask has a representative given by one such list; its cubed decoration count is exactly its list weight. Their total contribution forgone is O(y^{-p}). The only other nonempty proper primitive mask period is three, contributing O(2^p). Both are exponentially smaller than Δ(3p). This proves the claim.

For a direct finite lower bound with arbitrarily specified k, it also suffices to use a single mark per block of odd length p. Give each block the form \(0^a1^{p-a}\) with \(k-1\le a\le p-k\), enforcing \(1\le a\le p-1\) as well. If there are L'≥2 choices, the last one of each block has the same radius-(k−1) neighborhood. For any odd q≥3 at m=pq these lifts alone already force a loss of at least \(((L')^q-N_{L'}(q))/4\).

[Direct finite check of the observation classes](check_descent_observations.py)
