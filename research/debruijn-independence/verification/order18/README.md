# Exact independence number at order 18

The target is `OMA.S_oeis_a006946.indepNum 18 = 124174`. The lower certificate is the 32 KiB bitset in `../../certificates/binary-18.bits`, with bit zero representing the all-zero word. The upper certificate uses the cycles of even-parity completion on 19-bit circular words. The checker verifies each edge, the capacities and the coverage of all 262,144 words.

From a mathlib checkout at commit `0df444a360eaa60ab8c11dca51a86af692955474`, using Lean 4.33.1, run the following from its project root.

```sh
lake env bash /path/to/order18/replay.sh /path/to/open-math-agents /new/build/directory
```

Use a fresh build directory. The preparation script extracts the four upstream graph definitions, verifies their SHA-256 digest, and copies them verbatim into a module using two direct mathlib dependencies. This allows the kernel to check the same graph definitions with substantially lower memory than a full mathlib import.

The script emits and checks the Lean sources sequentially. The lower calculation has 128 batches of 2,048 words. The upper cover has 13,798 cycles in 144 batches. A number of these batches have zeroes in most positions of their coverage bitsets, so the generator emits those integers in bounded-size limbs. All decisions and all arithmetic certificates are checked by the Lean kernel. The final command prints the axioms of the exact theorem.

The final local kernel audit reports only `propext`, `Classical.choice` and `Quot.sound`. The lower, upper and exact audit output is preserved in [audit.txt](audit.txt).
