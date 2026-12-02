# Simultaneous three-block phase certificates

At circumference 15 both full binary necklace optima can avoid every locally forbidden three-block hole. At circumferences 21 and 27, all necklaces having such forbidden holes can be saturated together in one independent set while avoiding every forbidden phase. The following two larger claims concern the indicated subsystem.

| Circumference | Exceptional necklaces | Distinct touched words | Words selected |
| ---: | ---: | ---: | ---: |
| 21 | 4,096 | 69,760 | 33,432 |
| 27 | 65,536 | 1,442,304 | 698,958 |

The [exact classification](forest-three-block-forbidden-holes.md) indexes each exceptional necklace once at the first minority site of its shortest containing interval. For $m=3p$, enumerate the $p$-bit majority backbone in numerical order, the interval width $w=1,\ldots,p-1$ and every interior mask in numerical order. Positions 0 and $w-1$ are marked, with the singleton counted just once. The recorded byte at each entry gives the index $h$ of the $00$ edge. The verifier directly reconstructs each word's value as $[i-h-1]_m\bmod2$, checks every common window, checks that the hole is admissible, then tests both successors of every selected word. The certificate lengths are 4,096 and 65,536 bytes before compression. [21-site phases](forest-three-block-phases-21.bin.gz) · [27-site phases](forest-three-block-phases-27.bin.gz)

For the 15-site result the verifier reads the [order-14 simple optimum](../certificates/binary-14.bits) and checks that exactly one end of each of its 480 forbidden pairs is selected. Flipping the straight monotone rail gives a verified full loop-retained optimum. More generally a straight rail cannot meet any forbidden-pair endpoint. Every nonconstant monotone word has no nonempty proper border, since two identical mixed prefix and suffix strings would have their unique transition in shifted locations. The constant words occur only on odd frames. Thus this extra requirement survives every valid straight transfer. [Rail theorem](../loop-transfer.md)

Run the [certificate checker](check_three_block_phase_certificates.py) using Python's standard library to replay all three results independently of the search.
