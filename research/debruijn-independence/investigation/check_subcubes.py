"""Verify forced boundary families and the Boolean order against a full certificate."""
import argparse
import gzip
from itertools import product
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "verification"))
from even_certificates import check
from even_search import cycles


def verify(n, data, looped=False, check_circles=False):
    size = 1 << n
    mask = size - 1
    h = n // 2
    alt = mask // 3
    check(n, data, looped)
    if n < 4:
        raise ValueError("the orientation theorem requires n >= 4")

    def raw(w):
        return (data[w // 8] >> (w % 8)) & 1

    reverse = not raw(alt)

    def has(w):
        return raw(int(f"{w:0{n}b}"[::-1], 2) if reverse else w)

    def bit_after_transfer(w, sign):
        return has(w) ^ (w in sign)

    prescribed = {}
    for t in range(1 << h):
        w = int("".join("0" + x for x in f"{t:0{h}b}"), 2)
        for x, val in ((w, 1), (2*w, 0), (mask ^ (2*w), 1), (mask ^ w, 0)):
            if x in (0, mask):
                val = int(not looped)
            if not looped and x in (1, mask ^ (size // 2)):
                val = 0
            assert has(x) == val, (n, x, val)
            prescribed[x] = val
    assert len(prescribed) == 4 * (1 << h) - 4
    if looped:
        return len(prescribed), None

    seed = set()
    forced = 0
    one_mixed_ok = True
    for pairs in product(("00", "01", "11"), repeat=h):
        w = int("".join(pairs), 2)
        z = "".join(pairs)
        if "01" in pairs and "10" not in z:
            continue  # Exactly the odd two-block exceptions.
        seed.add(w)
        if pairs.count("01") == 1 and not has(w):
            one_mixed_ok = False
        nonzero = [a for a in pairs if a != "00"]
        if nonzero == sorted(nonzero, reverse=True):
            assert has(w)
            forced += 1
    assert forced == (h + 2) * (1 << (h - 1)) - 1
    assert len(seed) == 3**h - h
    for w in seed:
        for y in ((2*w) & mask, (2*w + 1) & mask):
            assert w == y or y not in seed

    chain = {(1 << t) - 1 for t in range(n + 1)}
    transfer_ok = all(not bit_after_transfer(y, chain) for x in chain
                      if bit_after_transfer(x, chain)
                      for y in ((2*x) & mask, (2*x + 1) & mask, x // 2, size // 2 + x // 2))
    assert transfer_ok == one_mixed_ok == all(has(w) for w in seed)
    if check_circles:
        for parity in (0, 1):
            for circle in cycles(n, parity):
                d = len(circle)
                if d == 1:
                    continue
                pins = [i for i, w in enumerate(circle) if w in seed]
                assert any(all(((i - j) % d) % 2 for i in pins) for j in range(d))
    return len(prescribed), (forced, len(seed), transfer_ok)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("n", type=int)
    parser.add_argument("bitmap", type=Path)
    parser.add_argument("--loops-retained", action="store_true")
    parser.add_argument("--check-circles", action="store_true")
    args = parser.parse_args()
    data = args.bitmap.read_bytes()
    if args.bitmap.suffix == ".gz":
        data = gzip.decompress(data)
    boundary, result = verify(args.n, data, args.loops_retained, args.check_circles)
    print(f"{boundary} boundary bits verified")
    if result:
        print(f"{result[0]} forced selections; {result[1]}-word seed; transfer works: {result[2]}")
