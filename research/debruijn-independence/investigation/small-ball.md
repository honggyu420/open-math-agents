# A small-ball local limit and the size of the even-order improvement

Let K(n) count signed words in the disk used in parity-recoloring.md. Then, as n tends to infinity through the even integers,

    K(n) ~ 4π² · 2ⁿ / n³.

The constructed independent set has (n−1)2ⁿ/(2n) + (2π²+o(1))2ⁿ/n⁴ members. Its improvement over the earlier zero-amplitude correction alone is asymptotic to 2π²·2ⁿ/n⁴. These are unconditional asymptotics for a concrete set, valid with loops retained. The proof below also measures the residual for ordinary odd necklaces with two missing coordinates.

## A planar local limit at scale 1/k

Let vⱼ=(cos(πj/k),sin(πj/k)) and Sₖ=Σⱼσⱼvⱼ for 0≤j<k, where the σⱼ are independent uniform signs. For every sequence rₖ with krₖ→c>0,

    Pr(|Sₖ|<rₖ) ~ rₖ²/k.

The characteristic function is χₖ(t)=∏ⱼcos(t·vⱼ). For |t|≤1/2, the exact identity Σⱼ(t·vⱼ)²=k|t|²/2 gives |χₖ(t)|≤exp(−a k|t|²) for an absolute a>0. At t=u/√k the expansion log cos x=−x²/2+O(x⁴) gives χₖ(u/√k)→exp(−|u|²/4) for fixed u.

For 1/2≤s=|t|≤32, an angle interval of absolute positive width has s cos α in [1/8,1/4]. Indeed between the two levels its width is at least 1/(8s). A positive fraction of the evenly spaced directions modulo π lie in that interval, where |cos(s cos α)|≤cos(1/8)<1. Hence |χₖ(t)| decays exponentially in k throughout this range. Here α is measured from the direction of t, and absolute values allow angles to be taken modulo π.

For 32≤s≤k^{3/2}, consider a neighborhood of a maximum of s cos α. Let D=s(1−cos α) range from 1 to 1+2π. This interval contains a subinterval of fixed positive length on which |cos(s−D)|≤1/2. On this subinterval the derivative dα/dD=(2sD−D²)^{−1/2} is at least [2s(1+2π)]^{−1/2}. Thus an angular interval of length at least a′/√s contributes factors of magnitude at most 1/2. The uniform angle grid hits it at least a″k/√s−1 times. Consequently |χₖ(t)|≤exp(−a‴k^{1/4}) on this entire frequency range for large k.

Take any smooth compactly supported f on the plane and let its Fourier transform use the phase exp(−it·x). Fourier inversion gives

    E f(Sₖ/rₖ) = rₖ²/(2π)² ∫ f̂(rₖt) χₖ(t) dt.

In the small-frequency region substitute u=√k t and use the Gaussian bound and dominated convergence. The integral of exp(−|u|²/4) is 4π. The frequencies from 1/2 to k^{3/2} give an exponentially small contribution by the preceding bounds, even after accounting for the area of this region. Above k^{3/2}, changing variables to y=rₖt bounds the entire contribution by a constant times ∫_{|y|≥rₖk^{3/2}}|f̂(y)|dy, which is o(k^{−3}) by rapid decay. Therefore

    E f(Sₖ/rₖ) = [rₖ²/(πk)] ∫ f(x) dx + o(k^{−3}).

Smooth upper and lower approximations to the indicator of the open unit disk can have integrals arbitrarily close to its area π. This proves the local limit, with the same leading term for the closed disk.

## Consequences for the two necklace constructions

The complemented-rotation signed polynomial at ζ=exp(i(π−π/n)) has exactly the radial law of Sₙ. Its coefficient directions modulo π are the directions of Sₙ up to permutation, reflection and individual sign changes absorbed by the uniform signs. Taking rₙ=2sin(π/n) gives the stated formula for K(n). For every fixed c>0 the zero-atom probability is at most Pr(|Sₙ|<c/n)∼c²/n³. Letting c tend to zero shows that the zero-amplitude word count is o(2ⁿ/n³). Inserting these two counts into the exact cut-size formula proves the comparison with the older Fourier construction.

For the ordinary m-th root sum of a uniform binary word, the sum of all m roots is zero, so changing each bit to its centered sign multiplies the amplitude by two. For odd m, the m root directions modulo π give the same grid as Sₘ, and the same law of the magnitude. Thus the fraction of ordinary words with |Z|≤2tan(π/(2m)) is asymptotic to 4π²/m³. Their number of necklaces is asymptotic to 4π²·2ᵐ/m⁴. Full-period words come in groups of m. The total number of imprimitive words is at most m2^{m/3}, since every proper divisor of odd m is at most m/3.

For the two-coordinate context midpoint z and ε=sin(π/(2m)), the midpoint's imaginary part differs from Im Z by at most ε. Some rotated sample has |Im Z|≥|Z|cos(π/(2m)). Thus every necklace outside this last disk has a context with |Im z|>ε. Given any prescribed context colors on this far region, every other necklace is an exception of which there are at most (4π²+o(1))·2ᵐ/m⁴. Removing the pins on any additional context set H increases the bound by at most 4|H|, because one context has just four two-bit completions.

On an odd cycle required to have precisely one monochromatic arc, fixing a single vertex color makes the condition a chain of binary implications. Walk from that vertex back to itself, and xor successive colors with the parity of the step number. The resulting sequence starts at the prescribed bit and ends at its opposite. One monochromatic arc in the original colors is equivalent to the transformed sequence changing exactly once, so it must be monotone in the direction determined by its start value. Thus the pinned-color feasibility problem for ordinary retained-loop necklaces reduces exactly to branching on at most one bit per remaining unanchored necklace and solving one 2-SAT instance per branch. At a necklace with split constant contexts, the corresponding exceptional saturation conditions must be supplied separately. The geometric count does not assert joint feasibility of the pins, or identify the minimum number of pins to release.

At m=29 the open disk contains 839,900 words or 28,964 necklaces. At m=31 it contains 2,760,304 words or 89,044 necklaces. Both lengths are prime and the two constant words are the only imprimitive ones. The integer calculation leaves zero unresolved comparisons at either precision:

    python3 small_ball_counts.py 29 31
    python3 small_ball_counts.py --precision 48 29 31
