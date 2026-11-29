# Four linear descents

Let $G_4(n)$ be the binary de Bruijn graph induced by words with at most four linear occurrences of 10. Use $n=2h$, $m=n+1$, and $\delta=1$ when constant loops are removed, zero otherwise. Set
$$
A_4=\delta+\frac{h\sum_{r=1}^4\binom m{2r}+5\binom m{10}}m.
$$

If $3\nmid m$, then $\alpha(G_4(n))=A_4$. If $m=3g$, put $c=(g-1)/2$. The cycle upper bound is $A_4-c/3$ and a construction attains $A_4-c/3-(c^3-c)/3$. Thus the formula is sharp also at $n=2,8$. Moving from three to four descents costs zero additional misses against the respective upper bounds.

The [circle count for three descents](descent-layers.md#counting-the-circles) applies again. A circle with four cyclic descents cannot repeat since its odd repetition factor would divide four. Five-descent circles contribute at most one selected endpoint omission per descent in the primitive period. Thus the only correction to $A_4$ comes from the shorter three-descent circles already counted.

## Choosing the phase for three visible marks

A mark is the start position of 10. A visible gap records the distance between two consecutive marks and the location of the unique 01 between them. Write $p(x)$ for the parity of a gap length and $t(x)$ for the [two-mark bit](descent-layers.md#three-descents), including its ascent-location tie break at $3x=m$. Thus $t$ is zero on even gaps. Keep the previous rule on words with at most two marks. For a word with three marks and internal gaps $x,y$, select when the first mark position is even, XOR the following bit:
$$
E(x,y)=\begin{cases}
0 &x\ \text{even},\\
1 &x\ \text{odd},\ y\ \text{even},\\
t(x)(1-t(y)) &x,y\ \text{odd}.
\end{cases}
$$

To check compatibility on a three-mark circle, let $g$ be the omitted enclosing gap, so $g+x+y=m$. Write $a=t(x),b=t(y)$. The endpoint omissions at the preceding mark have opposite values, the first equal to $u=[g\text{ even}]\oplus a$. The next mark has first endpoint value $v=[x\text{ even}]\oplus b$. As in the three-descent proof, a 00 edge is required between these pairs exactly when $B=p(x)\oplus a\oplus b$ is one. When $B=0$ the interior translation bit must be $a$. When $B=1$ and $g$ is odd it must be zero: the boundary values $1-u$ and $v$ are opposite, so there is only one end at which to put a 00 edge. When $B=1$ and $g$ is even both boundary values are zero and either bit is allowed. This last case follows directly from $x,y$ having opposite parity: $B=1$ forces $a=0$. If $g=2$ there is no interior to fill.

The displayed $E$ satisfies these rules. For two odd gaps, $B=1$ exactly when $a=b$, in which case $E=0$; for $a\ne b$, $E=a$. For two even gaps all bits are zero. With $x$ odd and $y$ even, $a=1$ forces $E=1$ and otherwise either value is allowed. With $x$ even and $y$ odd, $a=0$ and the default zero always works. In particular the bounds already obtained on all circles with at most three marks are preserved, including the same loss on primitive equal-gap triples with monochromatic offsets.

## Exactly one defect around four marks

Let $g_i$ be the successive marked gaps of a four-mark circle, indexed modulo four. Write $p_i=p(g_i)$ and $E_i=E(g_i,g_{i+1})$. At the omission of the first site of mark $i$, the first remaining mark is $g_i$ positions away, and the relevant translation bit is $E_{i+1}$. The membership there is $s_i=[g_i\text{ even}]\oplus E_{i+1}$, with the opposite bit at the second site. As before, the segment crossing gap $g_i$ needs a defect if and only if
$$
B_i=p_{i+1}\oplus E_{i+1}\oplus E_{i+2}.
$$

If there is a single odd gap, $E_j=p_j$ throughout, so exactly one $B_i$ is one. When such a defective gap $g_i$ is even, $E_{i+1}=0$ because the unique odd gap is $g_{i+2}$.

Otherwise write the cyclic gaps as $A,B,C,D$ where $A,B,C$ are odd and $D$ is even. The cyclic list of $E$ values is $(P,Q,1,0)$ with
$$
P=t(A)(1-t(B)),\qquad Q=t(B)(1-t(C)).
$$
Consequently $(P,Q)$ is one of $(0,0),(0,1),(1,0)$. The bits $p_j\oplus E_j\oplus E_{j+1}$ are respectively $(1,0,0,0)$, $(0,1,0,0)$ and $(0,0,0,1)$ in these cases. This list is just a cyclic shift of the $B_i$'s. The even gap $D$ is defective only in the first case; then $E_A=P=0$.

Each four-mark circle therefore has exactly one defective gap. At an odd defective gap, $1-s_i$ and $s_{i+1}$ are opposite, so one is zero. At an even defective gap both are zero by $E_{i+1}=0$. Place the 00 edge just after the second initial endpoint if $1-s_i=0$, otherwise immediately before the next first endpoint. Alternate elsewhere. The full circle is sharp. This determines membership of each four-mark word from its linear data alone: its three visible gaps determine the enclosing gap length, the two necessary $E$ bits, and, together with the first mark position, the offset of the omitted site. Within a fixed set of decorated gaps the interior translations alternate.

On five-mark boundary circles the two endpoint omissions of each mark have identical internal decorated gaps and first positions that differ by one, so they select exactly one endpoint. At a join between touching marked pairs write the five gaps as $2,b,c,d,e$. The first window of the join is just before the terminal endpoint of a four-mark segment carrying $v=[b\text{ even}]\oplus E(c,d)$. The second is just after the initial endpoint pair of another segment carrying opposite value $1-([b+2\text{ even}]\oplus E(c,d))=1-v$ at its second endpoint. Both windows are compatible with their respective endpoint, so they cannot both be selected. This argument also holds on a repeated five-mark circle when read in the primitive period. These checks establish independence on every shift and prove the formula.

[Executable construction and direct check of every shift](check_four_descent_layers.py)
