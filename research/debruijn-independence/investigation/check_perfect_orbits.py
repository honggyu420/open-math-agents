"""Count the full words on perfect complemented-rotation orbits of a certificate."""
import argparse
import gzip
from collections import Counter
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "verification"))
from even_certificates import check


def perfect_words(n, data, looped=False):
    selected = check(n, data, looped)
    size = 1 << n
    seen = bytearray(len(data))
    total = 0
    histogram = Counter()
    for start in range(size):
        if seen[start // 8] & (1 << (start % 8)):
            continue
        w, length, taken = start, 0, 0
        while True:
            seen[w // 8] |= 1 << (w % 8)
            taken += (data[w // 8] >> (w % 8)) & 1
            length += 1
            w = ((w * 2) & (size - 1)) | (1 ^ (w >> (n - 1)))
            if w == start:
                break
        assert length % 2 == 0 and 2 * taken <= length
        histogram[length // 2 - taken] += 1
        total += length * (2 * taken == length)
    lower = size - 2 * n * (size // 2 - selected)
    assert total >= lower
    return total, lower, dict(sorted(histogram.items()))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("order", type=int)
    parser.add_argument("bitmap", type=Path)
    parser.add_argument("--loops-retained", action="store_true")
    args = parser.parse_args()
    data = args.bitmap.read_bytes()
    if args.bitmap.suffix == ".gz":
        data = gzip.decompress(data)
    total, lower, hist = perfect_words(args.order, data, args.loops_retained)
    print(f"{total} words on perfect orbits, lower bound {lower}, orbits by deficit {hist}")
