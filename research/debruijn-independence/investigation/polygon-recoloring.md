# The annular gain in the complemented-rotation lower bound

Let `n` be even, write `δ=π/n`, `ζ=exp(i(π−δ))`, and take a signed word `a=(a₀,…,aₙ₋₁)` with `aⱼ∈{−1,1}`. Set `Z=Σaⱼζʲ` and `R=2 sin δ`. The [disk recoloring](parity-recoloring.md) gives an independent set of size `((n−1)2ⁿ+Kₙ)/(2n)`, where `Kₙ` is the **exact** number of words with `|Z|<R`. The [strict eligibility test](orbit-extensions.md) allows additional complemented-rotation orbits.

**Theorem.** As `n` tends to infinity through the even integers, all strictly eligible orbits outside the disk can be added simultaneously. The resulting increase in the independent set is

$$
\left(\frac{13\pi^4}{24}+o(1)\right)\frac{2^n}{n^6}.
$$

Already the word-independent eligibility test given by a circumscribed regular polygon increases the disk bound by `(π⁴/6+o(1))2ⁿ/n⁶`. Both gains apply with constant loops retained and hence also to the simple graph. In particular, for every sufficiently large even order there is an improvement over the disk bound. The comparison uses the exact `Kₙ`. Its known equivalent `4π²2ⁿ/n³` does not give a disk expansion to the precision of the new term. The result quantifies an existing finite construction and leaves the leading `2ⁿ/n²` gap to the necklace upper bound open.

## Which words can be recolored?

Extend the letters by `aⱼ₊ₙ=−aⱼ` to all integer indices. Write `sⱼ=Im(ζ⁻ʲZ)`. Under the complemented rotation the amplitude moves from `ζ⁻ʲZ` to `ζ⁻ʲ⁻¹Z`. At its `j`th context the two outside-neighbor scores are `sⱼ₋₁−aⱼR` and `sⱼ₊₁+aⱼR`. The eligibility test requires their signs to be `−aⱼ` and `aⱼ`, respectively. Hence every index with `|sⱼ|≥R` requires exactly the following two letters:

$$
a_{j-1}=\operatorname{sign}s_j,\qquad a_{j+1}=-\operatorname{sign}s_j.
$$

The index `j+n` gives the same requirements. If all `|sⱼ|<R`, the word automatically passes. This defines the regular `2n`-gon with inradius `R`. Its area is `2nR² tan(δ/2)`. Its excess over the disk is `πR²(δ²/12+O(δ⁴))`.

The projective angular distance to the imaginary axis is measured modulo `π`. Under one rotation the projective angle advances by `δ`. Let the closest of the `n` sampled angles be at distance `uδ`, where `0≤u≤1/2`. The next two distances are `(1−u)δ` and `(1+u)δ`. Up to angular endpoints, these samples occupy consecutive time indices around the maximum, and the ordinary imaginary scores alternate signs there. Three offending samples are impossible: the first and third would impose opposite values on their shared letter. For one offending sample there are two prescribed input signs. For two offending samples there are four different prescribed signs, since the indices of their letters, relative to the earlier sample, are `−1,0,1,2`. Their antipodes add no prescriptions.

Thus the annular region starts at radius `R`, crosses the three thresholds

$$
R\sec(u\delta),\qquad R\sec((1-u)\delta),\qquad R\sec((1+u)\delta),
$$

and has success weights `1, 1/4, 1/16` on the three successive pieces. These weights are asymptotic conditional-density factors. The word amplitude is computed from the same letters that are being prescribed. The local limit below justifies the factors without assuming that the letters and sector are independent.

All these radii are at most `R sec(3δ/2)<1` for all sufficiently large `n`. The [orbit recoloring argument](orbit-extensions.md) then applies to the union of all strict candidates and all disk words. In brief, each designated context has a unique designated incoming word, since its two incoming amplitudes differ by 2. On the designated contexts use the weight parity of that incoming word. The designated arcs become bichromatic, and the outside neighbor signs fixed by strict eligibility ensure that the nondesignated arcs preserve their total contribution. Complementation pairs the boundary arcs. Each added nonzero orbit has period `2n` and increases the selected set by exactly one.

## A local limit at polynomial resolution

We give the estimates needed to measure annular sectors of radial thickness of order `n⁻³`. Write `vⱼ=(cos(πj/n),sin(πj/n))`, and let `S=Σσⱼvⱼ` with independent fair signs. The law of `Z` is the same up to reflection and deterministic negations of individual signs. We will also condition on any fixed number of specified signs. This deletes the corresponding factors from the characteristic function and translates the sum by a bounded vector.

For every fixed `A>0` there is `c_A>0` such that, uniformly in `1/2≤|t|≤nᴬ`, the modulus of the conditional characteristic function is at most `exp(−c_A√n)` for all large `n`. To prove this, write the projected coordinates as `xⱼ=ρ cos(πj/n−φ)` with `ρ=|t|`. Put `h=2 sin(π/(2n))` and take the least `k≥0` with `s=ρhᵏ≤n`. Then `k` is bounded in terms of `A`, and `s≥1/2`: if `k>0`, then `s>nh`. The `k`th forward difference of `xⱼ` equals `s cos(πj/n−φ′)` for a suitable phase `φ′`, by the identity for a difference of complex exponentials.

For `1/2≤s≤32`, the angles for which `s cos θ` lies between `1/8` and `1/4` include an interval of absolute positive width, with signs immaterial. For `32≤s≤n`, work near a maximum and use `D=s(1−cos θ)` in `[1,1+2π]`. Some subinterval of fixed positive length has `s−D` at fixed positive distance from `πℤ`. Its angular width is at least a constant times `s⁻¹ᐟ²`, by `dθ/dD=(2sD−D²)⁻¹ᐟ²`. Uniformly in the phase, at least `c√n` grid angles therefore have the forward difference a fixed distance `η>0` from `πℤ`. We can discard `O(k)` boundary indices to keep differences inside the word. If all `k+1` original coordinates at such an index were closer than `η/2ᵏ` to `πℤ`, their binomial-coefficient difference would also be closer than `η`. Each original index participates in at most `k+1` differences. Consequently at least `c_A√n` original factors `|cos xⱼ|` are bounded away from one. Deleting a fixed number of factors preserves the exponential estimate.

At frequencies `|t|≤1/2`, the [small-ball Fourier estimates](small-ball.md) give a bound `exp(−c n|t|²)` and, at `t=u/√n`, convergence to `exp(−|u|²/4)`. Both are uniform under the finite conditioning: the unconditioned covariance is exactly `nI/2`, deleting finitely many factors changes it by `O(1)`, and the bounded translation contributes a phase tending to one.

For clarity, fix one angular sector and one of its three radial pieces `B`. We can cut the angle into `O(n)` sectors on which the indices and signs of the one or two offending samples are fixed. Each piece has area `Θ(n⁻⁵)`, diameter `O(n⁻²)`, perimeter `O(n⁻²)`, and distance `O(n⁻¹)` from the origin. The perimeter bound follows from the straight polygon sides and disk arcs of angular width `O(1/n)`; the radial sides have length `O(n⁻³)`. Smooth its indicator from inside and outside by eroding or expanding `B` by `σ=n⁻⁴`, then convolving with a nonnegative smooth mass-one bump of radius `σ`. The two integrals differ by `O(σ n⁻²+σ²)=O(n⁻⁶)`. This uniform bound also controls all boundaries when summed over sectors.

For either smoothed indicator, with integral `V`, Fourier inversion at `|t|≤1/2`, scaled by `u=√n t`, gives `(1+o(1))V/(πn)`. Indeed its Fourier transform at `u/√n` is `V(1+o(1))` for fixed `u`, its modulus is at most `V`, and `∫exp(−|u|²/4)du=4π`. The polynomial-frequency estimate with `A=6` makes the contribution for `1/2≤|t|≤n⁶` negligible. Beyond `n⁶`, bound the transform of the unsmoothed region by `V`. The remaining integral is at most `Vσ⁻²∫_{|y|>σn⁶}|η̂(y)|dy=o(V/n)` by rapid decay of the fixed bump transform. Thus `Pr(S∈B)=(1+o(1))area(B)/(πn)`, uniformly for these sectors, including after fixing any of the up to four relevant signs. Open or closed boundary conventions have the same leading term.

## The coefficient

Angular averaging makes `u` uniform on `[0,1/2]`. A wedge area is proportional to the difference of the squared radii, with `sec²(vδ)=1+v²δ²+O(δ⁴)` uniformly here. Relative to `πR²`, the weighted excess area outside the disk is therefore `δ²` times

$$
\mathbb E\left[u^2+\tfrac14\big((1-u)^2-u^2\big)
 +\tfrac1{16}\big((1+u)^2-(1-u)^2\big)\right]
=\tfrac1{12}+\tfrac18+\tfrac1{16}=\tfrac{13}{48},
$$

up to `O(δ⁴)` in the relative area. For the polygon alone retain just `E[u²]=1/12`. The conditional local density is `1/(πn)`. Substituting `R=2 sin δ` and `δ=π/n` gives `(13π⁴/12+o(1))2ⁿ/n⁵` strictly eligible words outside the disk. Divide by `2n` words per orbit to obtain the stated increase. The result concerns strict eligibility, regardless of any additional candidates obtainable by choosing colors at exact ties. The [sector checker](check_polygon_recoloring.py) enumerates the local sign constraints at sample angles and verifies the angular coefficient with rational arithmetic. The [finite construction](eligible_orbits.py) checks actual word orbits and the resulting independent sets.
