"""Recover a full optimum from its even-weight words and test every variation budget."""
import argparse
import gzip
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "verification"))
from even_certificates import check
from math import comb


def zero_sum_counts(n):
    m = n + 1
    counts = [[0] * m for _ in range(m)]
    counts[0][0] = 1
    for a in range(1, m):
        for t in range(a, 0, -1):
            for j, count in enumerate(counts[t - 1]):
                counts[t][(j + a) % m] += count
    return [row[0] for row in counts]


def recover(n, data, looped):
    mask = (1 << n) - 1
    if n < 2 or n % 2 or len(data) != (mask + 8) // 8:
        raise ValueError("incorrect order or bitmap size")
    result = bytearray(len(data))
    seen = bytearray(len(data))
    counts = [0] * (n + 1)
    variation = [0] * (n + 1)
    delta = int(not looped)
    target = zero_sum_counts(n)

    def get(bits, x):
        return (bits[x // 8] >> (x % 8)) & 1

    def put(bits, x):
        bits[x // 8] |= 1 << (x % 8)

    for x in range(mask + 1):
        t = bin(x).count("1")
        if t % 2 == 0 and get(data, x):
            put(result, x)
            counts[t] += 1
    for t in range(0, n + 1, 2):
        if 2 * (counts[t] - delta) != comb(n, t) - target[t]:
            raise ValueError(f"wrong even layer count at weight {t}")

    for x in range(mask + 1):
        t = bin(x).count("1")
        if t % 2 == 0 or get(seen, x):
            continue
        orbit, blocked = [], []
        w = x
        while not get(seen, w):
            put(seen, w)
            previous = (w >> 1) | ((1 ^ (w & 1)) << (n - 1))
            forward = ((w << 1) & mask) | (1 ^ (w >> (n - 1)))
            if get(result, previous) or get(result, forward):
                blocked.append(len(orbit))
            orbit.append(w)
            w = ((w << 1) & mask) | (w >> (n - 1))
        d = len(orbit)
        assert d % 2 == 0 and w == x
        if not blocked:
            if n >= 4 or d != 2:
                raise ValueError("unblocked orbit in a sharp instance")
            for w in orbit[::2]:
                put(result, w)
            continue
        for left, right in zip(blocked, blocked[1:] + [blocked[0] + d]):
            distance = right - left
            variation[t] += distance % 2
            if distance % 2 and distance > 1:
                raise ValueError(f"even free path at weight {t}")
            for i in range(left + 1, right, 2):
                put(result, orbit[i % d])
    for t in range(1, n, 2):
        if variation[t] != target[t] + 2 * delta:
            raise ValueError(f"wrong variation budget at weight {t}")
    return check(n, result, looped), variation[1::2]


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("order", type=int)
    parser.add_argument("bitmap", type=Path)
    parser.add_argument("--loops-retained", action="store_true")
    args = parser.parse_args()
    data = args.bitmap.read_bytes()
    if args.bitmap.suffix == ".gz":
        data = gzip.decompress(data)
    count, budgets = recover(args.order, data, args.loops_retained)
    print(f"order {args.order}, {count} recovered, odd-weight variation {budgets}")
