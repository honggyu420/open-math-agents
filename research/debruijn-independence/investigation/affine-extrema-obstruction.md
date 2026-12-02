# At least 2.9 percent of quintuple leaders must be strictly between the affine extrema

Let $m$ be an odd prime. For any compatible choice of leaders, let $Q_m$ be the number of pure five-mark necklaces whose leader is neither the minimum nor the maximum of the five affine scores $5x_i-im$. The leaders on triples may be arbitrary. If $D_{m,5}$ counts all pure five-mark necklaces, then the following lower bound holds uniformly over compatible choices:
$$
\frac{Q_m}{D_{m,5}}\ \ge\ \frac{29}{1000}-o(1).
$$
Moreover, every prime $m\ge23$ already requires a nonextremal quintuple leader. Every smaller prime admits compatible leaders that are affine extrema on every pure necklace. These are restrictions on skeleton witnesses; they do not assume the full conjecture.

## The local obstruction

Choose odd $w,x,y,z\ge3$, each less than $m/5$. Write
$$
t=w+x+y,\qquad s=x+y+z,\qquad b=m-s-t,
$$
and require $s,t,b>m/5$. Call the set of such ordered quadruples $\Omega_m$. Consider the pure necklaces below, rooted as written, with ranks starting at zero.
$$
B=(x,y,z,b,t),\qquad D=(w,x,y,s,b),\qquad C=(b,t,s).
$$
The affine score increases across a gap $g$ by $5g-m$. In either quintuple it decreases for the first three gaps and then increases for the final two. Thus the two extrema have ranks 3 and 0. Either leader gives phase **one** at rank 2, since the clockwise rank distance to the leader is respectively 1 or 3.

For the [rooted gap contractions](pure-gap-rewrites.md), contracting $B$ at rank 2 yields gaps $(b,t,x+y+z)=C$ at rank 0. Contracting $D$ at rank 2 yields $(s,b,w+x+y)$, the rooting of $C$ at rank 2. If both quintuples have extremal leaders, the phases of $C$ at ranks 0 and 2 are therefore both zero. A triple must have one active phase, forcing its rank 1 rooting $(t,s,b)$ active.

Now interchange $w,z$. The new triple is $C'=(b,s,t)$. If both quintuples for this reversed choice of outer parameters were also extremal, the rooting $(s,t,b)$ would be active as well. It conflicts with $(t,s,b)$ by the equal-size transfer
$$
(t,s,b)\longleftrightarrow(s,t,b).
$$
If $s=t$, this transfer is a loop. Hence every ordered parameter quadruple needs a nonextremal leader on at least one of the up to four quintuples involved.

One such witness exists at all primes $m\ge23$. Take $w=x=y=z=a$ with $m/15<a<2m/15$ odd and at least three. The three large gaps become $3a,3a,m-6a$. Use $a=3$ at $m=23,29$. For $m>30$ the interval has width greater than two and contains an admissible odd integer. For the primes $5,7,11,13,17,19$, the [finite checker](check_affine_extrema.py) enumerates all assignments of the two allowed extrema on every pure class and finds a compatible one. Circumference three is immediate.

## Counting the forced changes

Each quintuple of either type has a unique clockwise run of three small gaps followed by two large gaps. As a $B$ word it determines $x,y,z,b,t$ in order, and hence $w=t-x-y$. As a $D$ word it determines $w,x,y,s,b$, and hence $z=s-x-y$. Therefore a quintuple can appear for at most one tuple in each role. Counting also the interchange of $w,z$, a single nonextremal quintuple can cover at most four ordered quadruples. This gives $Q_m\ge |\Omega_m|/4$.

Normalize each small gap by $m/5$. The four scaled variables lie in the unit cube. The inequalities on the three large gaps become $w+x+y>1$, $x+y+z>1$, and $w+z+2(x+y)<4$ in normalized coordinates. Write $r=x+y$. For $0\le r\le1$ the density of $r$ is $r$. The region for $w,z$ is the square with both greater than $1-r$, of area $r^2$. Its integrated contribution is $1/4$.

For $1\le r\le2$, put $v=2-r$. Its density is $v$ and the remaining constraint is $w+z<2v$. Its area is $2v^2$ for $0\le v\le1/2$ and $1-2(1-v)^2$ for $1/2\le v\le1$. Integrating these areas against $v$ gives $1/32+31/96=17/48$. Thus the total volume is $29/48$. Because the odd-gap grid has spacing $10/m$ in each coordinate, and the polytope boundary has measure zero,
$$
|\Omega_m|\sim (29/48)(m/10)^4.
$$
The lower bound of three instead of one on integer gaps removes only a boundary contribution. Finally there are
$$
D_{m,5}=\tfrac15\binom{(m-7)/2}{4}\sim m^4/1920
$$
pure five-mark necklaces. To count them, write each gap as $3+2j$ and divide the number of ordered gap words by five, which is valid at prime circumference. Substitution into $Q_m\ge|\Omega_m|/4$ yields $29/1000$.

The checker verifies the physical affine ranks, both contractions, the transfer (including loops), and the incidence multiplicity. For small primes it also tests the requirement of a nonextremal quintuple by exhausting all three possibilities on the involved triples.
