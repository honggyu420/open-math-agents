# Coordinated changes of the radii on complemented-rotation orbits

There is an exact family of cuts with a real parameter $t_O$ per complemented-rotation orbit. The compatibility conditions reduce to equalities and implications between thresholds of these parameters. All nonperfect orbits still make the original two monochromatic arcs. Thus a consistent assignment can be checked by counting the orbits that cross a single radial threshold, even when thousands of orbits change together.

The [finite solver and independent integer verifier](forest_orbit_apertures.py) give the following actual loop-retained cuts. The last column counts nonzero orbit parameters. The verified exact graph maxima at these orders were already known.

| $n$ | Unit-disk cut | Coordinated cut | Gain | Changed orbit parameters |
|---:|---:|---:|---:|---:|
| 16 | 30,832 | 30,834 | 2 | 35 |
| 18 | 124,155 | 124,166 | 11 | 273 |
| 20 | 499,279 | 499,309 | 30 | 1,103 |
| 22 | 2,005,872 | 2,005,937 | 65 | 2,587 |

## The family

Use the notation $\zeta,Z,P,\tau$ and $\delta=\pi/n$ of the [unit-disk construction](forest-translated-disks.md). Choose $|t_O|<1/2$. For a word $w$ of orbit $O$, the incoming prescription at its suffix is $P(w)+k\pmod2$ when

$$|Z(w)-2k|<1+(-1)^k t_O,$$

and $\mathbf1_{\Im Z(w)>0}$ outside the disks. Adjacent radii sum to 2, so within each single orbit the translated open disks do not overlap. The two incoming prescriptions at a context need not agree because their radii depend on different orbits.

If they all agree, the cut has perfect alternation exactly on the orbits with $R_O<1+t_O$. Every other orbit contributes $n-1$ words out of $2n$, for $n\ge4$. Indeed on a fixed orbit the radial intervals cut by discs of consecutive positive center distances $2k$ have disjoint interiors because adjacent radii sum to 2. The antipodal pair of windows for the only available center index $\pm k$ has a common constant normalized color $k\bmod2$. At each axis, a nonempty sampled window is a consecutive block straddling the original normalized color change. Its angular half-width is at most $\arcsin(3/4)$ and $2\arcsin(3/4)+\pi/4<\pi$. As in the unit-disk proof, the single change shifts to one of its block edges. The zero-amplitude orbits are always central. This proves the asserted count, with arbitrary real-axis fallback at an isolated crossing in the absence of a window. The constructions below choose parameters away from boundary ties.

## Exact compatibility by nested implications

Write $z=(-1)^{P(w)}Z(w)$, and normalize the suffix prescription by adding $P(w)$ modulo 2. At an upper point $\Im z>0$ the fallback is 1 and only an even-indexed disk can convert it to 0. At a lower point the fallback is 0 and only an odd-indexed disk can convert it to 1. On the real axis classify the point as upper if $P(w)=1$ and lower otherwise, so that the physical fallback there is zero. Define

$$d(w)=\begin{cases}
\operatorname{dist}(z,4\mathbb Z)-1 & \text{at upper points},\\
1-\operatorname{dist}(z,2+4\mathbb Z) & \text{at lower points}.
\end{cases}$$

Away from ties, the normalized prescription is 1 exactly when $t_O<d(w)$. The other incoming word is obtained by flipping the first signed letter. It toggles $P$ and sends $z$ to $2A-z$ with $A=(-1)^Pa_0\in\{\pm1\}$. It exchanges upper and lower points and gives the exact opposite threshold. None of these thresholds is zero, by the algebraic unit-radius exclusion in the unit-disk note.

For $h>0$ define the activation flags $O^+(h)=[t_O>h]$ and $O^-(h)=[t_O<-h]$. For each context orient its two incoming words so the first has $d(w)=h>0$. If their orbits are $O,O'$, their physical colors agree exactly when

$$O^+(h)=O'^-(h).$$

Include only the finite list of threshold heights up to a chosen parameter cap, together with the radial thresholds of the candidate orbits. On each signed orbit, activation at a higher height implies activation at every lower height. The two signs of a given orbit may not both be active. Conversely, any finite assignment satisfying the equalities, implications, and sign exclusions is realized by choosing a parameter of the chosen sign strictly between the largest activated and the next larger height, or zero when nothing is activated. Choose the cap away from the thresholds or permit a tiny extra margin above a last activated height. This gives a two-literal satisfiability description of the entire family; the remaining size objective is to reward newly perfect outer orbits and subtract newly imperfect inner orbits.

Starting from any desired outer activation and following equalities and lower-height implications gives its unique least required set of activations. An internal opposite-sign collision makes the desired change impossible. Two separately feasible closures may be combined precisely when they do not demand opposite signs at a common orbit. Thus a finite optimizer can use a variable for each feasible outer root, implications for further roots it forces, a prohibition on every incompatible pair, and one cost variable for each forced inner loss. A maximizer can always be sought among such unions: removing all activations not required by the newly perfect outer roots preserves those gains and can only reduce inner losses.

## Reproduction and remaining issue

For example, run `uv run --with scipy python investigation/forest_orbit_apertures.py --milp 16 18 20 22`. The optional optimizer proposes assignments using rounded thresholds. A separate pass constructs rational parameters, computes signed amplitudes with rigorously bounded errors using rational root isolation, checks agreement of both physical prescriptions at every context, verifies every orbit's actual defect count and counts every selected directed arc. The table reports these last integer checks; it asserts no optimum for the unrestricted choice of radii.

A tempting approach to the cubic deficit would be to permit $|t_O|\le\lambda/\sqrt n$ and realize equally likely endpoint choices at every orbit. In that hypothetical distribution the averaged central count uses disks of radii $1\pm\lambda/\sqrt n$. The [local Fourier expansion](unit-disk-asymptotic.md) gives an increase $(\lambda^2/2+o(1))2^n/n^3$ in the expected cut over the unit-disk count. Such a distribution requires global compatibility. A conflicting pair of endpoint choices at even a single context prevents it, and the finite construction does not establish an all-order increase on this scale.
