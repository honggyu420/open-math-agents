# Extending a prime-length descent selector two layers at a time

Fix an odd prime circle length \(m\). A [descent selector](descent-selector.md) assigns each nonempty circular set \(D\) of pairwise nonconsecutive marks one of its marks \(a(D)\), equivariantly under rotation. Deleting a different mark \(j\) must preserve the parity of the clockwise distance from \(j\) to the chosen mark. Existence would prove the even-order binary de Bruijn conjecture at \(n=m-1\).

Suppose choices through \(k-1\) marks are fixed and satisfy their deletion conditions, with \(k\ge2\). There is an exact decision procedure for extending them simultaneously through \(k\) and \(k+1\) marks. When \(k+1\) is even it requires only 2-SAT. When \(k+1\) is odd, ternary clauses are needed only on upper circles whose gaps are **all odd** and whose values lack a fixed anchor. The procedure tests a specified lower-layer choice. Such a choice can fail to extend.

## A single exceptional gap

List a set's marks as \(d_0<\cdots<d_{r-1}\) in \(0,\ldots,m-1\). Write \(a_i=a(D\setminus\{d_i\})\) for the lower chosen mark, represented in this same interval, and set
\[
t_i=(a_i\bmod 2)\mathbin{\mathrm{xor}}[a_i<d_i].
\]
Unwrap the lists by \(d_{i+r}=d_i+m\) and \(t_{i+r}=1-t_i\). Count transitions \(t_i\ne t_{i+1}\) over exactly \(r\) gaps, including the closing gap.

There are no possible leaders unless there is exactly one transition. If it occurs between \(d_i\) and \(d_{i+1}\), the complete set of possible leaders consists of those endpoints of this gap whose **unwrapped** parity equals \(t_i\), reduced modulo \(m\). Thus an odd exceptional gap forces one choice. An even exceptional gap gives either two choices or none.

Indeed, for a proposed leader \(a\ne d_j\), the deletion condition becomes \(t_j=(a\bmod2)\mathbin{\mathrm{xor}}[a<d_j]\), since reducing the distance \(a-d_j\) modulo odd \(m\) flips parity just when \(a<d_j\). This list is constant before \(a\) and takes the opposite value after it. At \(a\) either value is permitted. The displayed test follows, including for \(a=d_0\) by unwrapping around the closing gap. Conversely, either indicated endpoint satisfies every required equality.

If both endpoints of a gap \(I\) are allowed, switching from one endpoint to the other changes the forecast for adding an external mark \(j\) **exactly when** \(j\) lies inside \(I\). The distance between the endpoints inside \(I\) is even. Their clockwise distances from \(j\) therefore have the same parity unless the distance comparison wraps around \(j\) between the endpoints.

## Exact binary clauses outside the all-odd case

Apply the single-gap test independently to each \(k\)-mark necklace. A missing choice means the extension fails immediately. Give each necklace with two choices one Boolean variable, using rotated choices on its labeled representatives. At prime \(m\) all nonempty admissible mark sets have full period, so there is no stabilizer ambiguity.

Now consider a \((k+1)\)-mark circle. Each forecast \(t_i\) is a constant, a Boolean variable, or its negation. It can depend on a variable only when the two gaps on the sides of the deleted mark have the same parity. Indeed their union must be the ambiguous even gap of the lower necklace, which is the only lower gap containing the newly inserted mark. In particular, a change in consecutive gap parities guarantees a fixed forecast.

Impose the following conditions on the forecasts.

1. At an even gap with endpoint parity \(p\) in the unwrapped list, disallow the transition \(1-p\) to \(p\). This is one binary clause. Both orientations of a transition are allowed at an odd gap.
2. If any \(t_j\) is constant, begin the unwrapped list there and end one circuit later at \(1-t_j\). For initial zero impose \(t_i\le t_{i+1}\) along this list. For initial one impose \(t_i\ge t_{i+1}\). These binary clauses are exactly the single-transition test.
3. If no entry is constant, all upper gaps are odd. Uniform gap parity is necessary by the preceding observation and even gaps cannot sum to odd \(m\). On the linear list \(t_0,\ldots,t_k\), forbid each ordered subsequence \(010\) and \(101\). In other words, require \(\mathrm{NAE}(t_i,\neg t_j,t_l)\) for \(i<j<l\). The linear list then has at most one change. If it has no changes the closing gap supplies the unique transition. If it has one the closing gap supplies none.

Every admissible even-cardinality subset of an odd circle has at least one even gap and one odd gap, so the second case applies to every upper necklace when \(k+1\) is even. Once the conjunction over all upper necklaces is solved, choose either admissible endpoint on each upper necklace. They are independent decisions within this two-layer extension. Future layers can impose further conditions on them.

At prime \(m\), the number of all-odd necklaces of cardinality \(r\) is zero unless \(r\) is odd and \(3r\le m\), and otherwise equals
\[
\frac1r\binom{(m-r-2)/2}{r-1}.
\]
Write each gap as \(3+2x_i\). The nonnegative \(x_i\) sum to \((m-3r)/2\). No proper cyclic shift can fix the gap list, by primality of its total length. This gives the count. There are at most **891** nonsingleton exceptions in all layers at \(m=37\), and **2,478** at \(m=41\). Some of these also have a fixed forecast.

The total number of such necklaces is asymptotic to \(\rho^m/m\) through primes, where \(\rho^3=\rho+1\) and \(\rho=1.32471795\ldots\). The ordinary gap series is \(G(z)=z^3/(1-z^2)\). The number of labeled circular sets is \([z^m]zG'(z)/(1-G(z))\), obtained by distinguishing a first mark in an ordered gap list and then forgetting it. Its unique dominant pole occurs at \(z=1/\rho\), with singular part \(1/(1-\rho z)\). The uniqueness follows from the positive gap terms at coprime lengths 3 and 5. Every labeled orbit has size \(m\). For comparison, the unrestricted cyclic mark sets have growth base \((1+\sqrt5)/2\), from the independent sets of a path.

## A necessary cost of changing the leader

The choices on pairs orient the graph of admissible pairs. Direct the edge from the chosen mark to the other. Write \(S\) for the out-neighbors of zero and \(e(S)\) for the number of circularly consecutive pairs inside \(S\). Rotation symmetry makes every out-degree \((m-3)/2\). A transitive tournament on an admissible triple permits its source as leader with no changes on deleting any other mark. A directed triangle requires a change at one such deletion for every possible leader.

The exact number of these forced-switch triples is
\[
m\left(\frac{(m-5)(m-7)}{24}+e(S)\right).
\]
There are \(m(m-4)(m-5)/6\) admissible unordered triples. The transitive ones have a unique source, counted by choosing two of its out-neighbors and removing the \(e(S)\) nonedges. Subtraction gives the formula. Thus the proportion of admissible triples forcing a changed choice tends to one quarter. A fixed priority ordering with an unchanged winner under all such deletions cannot implement an equivariant selector for primes \(m\ge11\).

On a triple with three odd gaps, the two potential choices other than an observer lie on opposite parity sides of that observer. Any valid selector must therefore use a pairwise source on this triple. On a triple with one odd gap, the parity comparison between marks forms a transitive tournament, and its middle element always obeys the deletion condition. Each other observer sees both remaining marks on the same side. Thus at the first extension from pairs to triples, the all-odd directed triangles are exactly the obstructions.

[Direct enumeration of the gap test, projected clauses, and exceptional mask counts](check_prime_selector_layers.py)
