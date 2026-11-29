# Every sharp simple set admits a straight transfer

Let `n=2h≥4`. Suppose `S` is an independent set attaining the necklace upper bound in the binary simple de Bruijn graph. Reverse all words if necessary so that `(01)ʰ` belongs to `S`. Write `A=00`, `B=01`, `C=11` and let `J` denote reverse complementation of a word. The set `J(S)` is also a sharp simple set with this same orientation.

**Theorem.** Toggling the `n+1` words `0ⁿ⁻ᵗ1ᵗ`, `0≤t≤n`, in `S` gives a sharp independent set with constant loops retained. This is the unique straight transfer for `S`. Consequently `S` contains every coordinatewise ordered word over `A,B,C` except for the `h` monotone words `AⁱBCʰ⁻¹⁻ⁱ`. The reversed statement holds in the opposite orientation. The theorem is conditional on a sharp simple set; its existence in every even order remains open.

The proof forces the two-block defect locations required by the [straight-path criterion](rail-rigidity.md). The final implication for ordered words is the [coordinatewise-order equivalence](coordinatewise-order.md).

## Four runs and three overlap identities

For integers `p,s,j≥0`, `q≥1` with `p+q+s+j+1=h`, take the length-`n+1` circular word

$$
D(p,q,s,j)=\underbrace{0^{2q}}_E\ \underbrace{1^{2s+1}}_U\ \underbrace{0^{2p+1}}_V\ \underbrace{1^{2j+1}}_W.
$$

Every such circle is primitive: its even zero run is unique. An omission denotes the `n`-window starting just after the omitted bit. Write `F,H,T` for the windows omitting the first `E`, first `U`, and last `U`, respectively. With arguments `(p,q,s,j)` understood, they are

$$
F=A^{q-1}BC^s A^pBC^j,\qquad H=C^s A^pBC^j A^q,\qquad T=A^pBC^j A^q C^s.
$$

The following are ordinary shift-neighbors of the indicated omissions. Each is distinct from its omission since that omission contains both letters and a word equal to its one-step shift must be constant.

| Omission | Shift applied to its window | Neighbor |
| --- | --- | --- |
| Last `E` | Prepend one, drop final zero | `Cˢ⁺¹ Aᵖ B Cʲ Aᑫ⁻¹`, equal to `H(p,q−1,s+1,j)` when `q>1` |
| First `V`, `p>0` | Drop initial zero, append one | `Aᵖ⁻¹ B Cʲ Aᑫ Cˢ⁺¹ = T(p−1,q,s+1,j)` |
| Last `W`, `j>0` | Prepend zero, drop final one | `Aᑫ B Cˢ Aᵖ B Cʲ⁻¹ = F(p,q+1,s,j−1)` |

On a sharp odd necklace the membership sequence alternates except on exactly one edge, whose endpoints are both unselected. On an arc, if the endpoint memberships differ by its length modulo two, every edge on that arc alternates. All arcs below are proper. The position-parity theorem supplies the needed words over `A,B`, including each one-hot `AᵖBAᑫ` with `q≥1`. The other base case is a nonexceptional one-`B` word beginning with `B`, supplied by the reverse-complement version of the unconditional order theorem. [Position-parity theorem](parity-position-subcubes.md) · [Unconditional order theorem](coordinatewise-order.md)

## Induction on the two odd runs

We prove that all odd-indexed omissions of `U`, counting from 1 in forward order, are selected on every `D`. In particular both `H` and `T` are selected. As a second induction assertion, `F` is selected whenever `p>0` and `s=0`. Induct on `k=p+j`, proving these statements for **all** oriented sharp sets simultaneously. This lets us use the results for `J(S)` without assuming that `S=J(S)`.

**First stage: the singleton `U` at this `k`.** Take `s=0`. If `p=0`, `T=BCʲAᑫ` starts with `B` and is nonexceptional. If `j=0`, `T=AᵖBAᑫ` is a nonexceptional one-hot word since `q≥1`, and `F=A^{q−1}BAᵖB` is selected by position parity. These include `k=0`.

When `p,j>0`, the last `W` omission is excluded by `F(p,q+1,0,j−1)` and the first `V` omission by `T(p−1,q,1,j)`. Both neighbors are selected by the outer induction at `k−1`. The arc between these two unselected endpoints through `E` and singleton `U` has `2q+2` edges. It alternates, selecting both the first `E` and the singleton `U`. This proves the second assertion at `k` and gives, for every oriented sharp set,

$$
A^pBC^j A^q\text{ is selected whenever } p+j=k,\quad q=h-1-k\ge1.\tag{1}
$$

**Second stage: arbitrary `U` at this `k`.** Fix `p,j` with `p+j=k` and induct upwards on `q=1,…,h−1−k`, so `s=h−1−k−q`. For `q=1`, the neighbor of the last `E` from the table is `Cˢ⁺¹AᵖBCʲ`. It is `J(AʲBCᵖAˢ⁺¹)`. Apply (1) with `p,j` interchanged to the oriented set `J(S)`, noting `s+1=h−1−k`; the neighbor belongs to `S`. For `q>1` the same neighbor is `H(p,q−1,s+1,j)`, selected by the inner induction. In either case the last `E` is excluded.

If `p>0`, the first `V` is excluded by the selected `T(p−1,q,s+1,j)` at smaller `k`. The arc from the last `E` to the first `V` through `U` has `2s+2` edges between two unselected endpoints. If `p=0`, the last `U` instead gives a known selected endpoint: `T=BCʲAᑫCˢ` starts with `B` and is nonexceptional since `q≥1`. The arc from the last `E` to this endpoint has `2s+1` edges. In either case the arc alternates, selecting all odd omissions of `U`. This closes both inductions.

## From the singleton result to the transfer

In a two-block circle with even zero run of length `2ℓ≥4` and one run of odd length `2j+1`, omitting zero number three gives `Aˡ⁻²BCʲA`, selected by (1). In the even run the first omission is unselected and the unique equal-membership pair is at positions `(1,2),(3,4),…` by the paired-word theorem. The third omission can be selected only when the defect is at `(1,2)`. A zero run of length two already has that defect. Apply the same result to `J(S)`: reversal reverses run positions and complementation exchanges the symbols. In `S` the defect in every even one run therefore occurs at its last two positions. The straight-path criterion gives the asserted ascending transfer, including its uniqueness, and the ordered-word equivalence gives all the claimed inclusions.

The [finite replay](check_universal_transfer.py) constructs each actual circle, checks the shift-neighbor identities, and tests the forced omissions against every possible location of its unique defect. From the repository root run `python3 investigation/check_universal_transfer.py 4 8 16 32 64`.
