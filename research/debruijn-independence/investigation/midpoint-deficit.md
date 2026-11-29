# The asymptotic deficit of the raw midpoint-sign coloring

Let m=n+1 be odd, δ=π/m, θ=π−δ, ε=sin(δ/2), h=cos(δ/2), ζ=exp(iθ), and φ=(π+θ)/2. For a uniformly random binary circular m-word put Z=e^{iφ}Σⱼwⱼζʲ=x+iy. A context hides positions m−1 and 0. Its raw midpoint color is the sign of the imaginary part obtained by replacing both missing bits by 1/2. Fix either color at ties. Let pₘ be the probability that the two successive contexts of a uniform word have the same midpoint color. Then

    pₘ = 1/m + (3/2+o(1))/m².

Consequently this directed cut on order-n words falls short of the loop-retained necklace upper bound by (3/4+o(1))·2ⁿ/m². The formula concerns this specific coloring and does not give the independence number.

## Restricting to the unit disk

Compare the midpoint colors to the signs of Im Z and Im(ζ⁻¹Z) for the respective completions. On each nonzero-amplitude necklace the harmonic signs give exactly one equal-color arc among its m rotations. The period is m, since a nonidentity rotation multiplies the nonzero amplitude by a nontrivial m-th root. The rotation steps (m−1)/2 places on the regular m-gon, and a diameter separates consecutive blocks of (m−1)/2 and (m+1)/2 places, with either choice allowed at the one possible axis sample.

If |Z|>1, the raw midpoint can differ only where |Im Z|≤ε. The projective angular grid has spacing π/m, so at this radius at most one sample is susceptible. Changing its sign when it is susceptible is the same as moving the diameter past that sample and no others: it is strictly closer to the original diameter than any other sample. Thus the sum of the differences in equal-arc indicators on every such necklace is zero. Average over whole necklaces before conditioning on particular bits; the same cancellation need not hold within each bit class separately.

The harmonic equality probability is 1/m up to an exponentially small error. Indeed Z=0 has probability at most 2^{−φ(m)}, where here φ(m) denotes Euler's totient: the powers of ζ span the cyclotomic field of degree φ(m). Conditioning on coefficients outside an independent basis leaves at most one assignment realizing zero. For odd m, φ(m)≥√m, by the prime-power product formula.

## Conditional density in the thin strip

Write a=w₀, b=w_{m−1}, c=w₁ and Y=y/ε. Conditional on these three bits, for each fixed bounded Jordan-measurable region D in the (x,Y) plane,

    Pr((x,Y)∈D | a,b,c) = (4ε/(πm)) [area(D)+o(1)].

To see this, center the other binary bits. Their characteristic function, up to a bounded translation, is a product of cos((t·vⱼ)/2) for the directions of the ordinary m-th roots with three factors omitted. The proof in small-ball.md applies after this factor of two in the argument. Each intermediate-frequency arc loses at most three of the bounded-away-from-one factors. In the Gaussian range the missing three terms change the covariance by O(1), and the bounded translation has phase tending to one at frequency u/√m. The limiting characteristic function there is exp(−|u|²/16).

More explicitly, use a smooth compactly supported test f(x,y/ε) in Fourier inversion. Its scaled transform is ε f̂(t₁,ε t₂). The Gaussian integral at frequency u/√m is 16π and Fourier inversion divides by (2π)², giving the coefficient 4ε/(πm). Frequencies between a fixed small constant and m^{3/2} are exponentially suppressed in a positive power of m. In the remaining tail, |(t₁,εt₂)|≥εm^{3/2}, so rapid decay of f̂ makes its integral after the change of variables o(m^{−2}). Smooth upper and lower approximations give the claim for D. The same statement applies to bounded regions converging away from a finite union of measure-zero curves, by enclosing the varying pieces in arbitrarily small fixed neighborhoods of those curves.

Ties can alternatively be excluded globally. The real-linear projection used here, restricted to K=Q(ζ) as a map of rational vector spaces, has rank φ(m)/2. More precisely its kernel for the imaginary coordinate of e^{iφ}W is the fixed space of W↦−ζ⁻¹conj(W) in K, since exp(2iφ)=−ζ. Multiplication by ζ−ζ⁻¹ interchanges the two rational eigenspaces of this involution. Removing finitely many binary coefficients drops the image rank by at most that many. Therefore any prescribed harmonic or midpoint imaginary coordinate has probability at most 2^{O(1)−φ(m)/2}, even after conditioning on the three bits.

## Computing the constant

Given a,b,c, the first raw score divided by ε is Y+1−a−b. The second is −2hx−cos(δ)Y+1−a−c. The harmonic scores omit the shifts 1−a−b and 1−a−c. Each pair has equal signs precisely on the interval between the two zeros as functions of Y, up to ties. Inside the unit disk |Z|≤1 all these intervals have uniformly bounded endpoints. As m tends to infinity the disk constraint becomes |x|≤1 away from its two boundary lines. The limiting lengths in Y are

    raw: |d−2x|,       harmonic: 2|x|,       d=2−2a−b−c.

For |d|≤2 their integrated difference over −1≤x≤1 is d²/2, by splitting the absolute values at x=0 and x=d/2. The independent bits give E d=0 and E d²=(4+1+1)/4=3/2. Multiplying by the thin-strip density and using ε∼π/(2m) gives an excess equality probability (3/2+o(1))/m².

Every length-n arc has two length-m completions, so the above probability equals the fraction of monochromatic arcs. The directed cut selects half the bichromatic arcs. The necklace upper bound uses the ideal equality fraction N(m)/2ᵐ=1/m+O(m2^{−2m/3}), since all proper periods of odd m are at most m/3. This proves the cardinality statement.
