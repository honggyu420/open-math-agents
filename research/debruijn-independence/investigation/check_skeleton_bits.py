"""Check skeleton compatibility using only endpoint bits and neighboring pairs."""
import argparse
import gzip
from pathlib import Path

from check_skeleton_lift import records
from skeleton_lift import coordinates


def endpoint_key(m, sites):
    gaps = tuple((b - a) % m for a, b in zip(sites, sites[1:] + sites[:1]))
    roots = [i for i, gap in enumerate(gaps) if gap % 2 == 0]
    if len(roots) != 1:
        raise ValueError("expected one even gap")
    i = roots[0]
    return gaps[i:] + gaps[:i]


def verify(m, raw):
    pure = {}
    bits = {}
    for i, gap in enumerate(records(m)):
        if i >= len(raw):
            raise ValueError("rank stream is short")
        if gap[0] % 2:
            pure[gap] = raw[i]
        else:
            if raw[i] > 1:
                raise ValueError("invalid endpoint bit")
            bits[gap] = raw[i]
    if len(raw) != len(pure) + len(bits):
        raise ValueError("extra rank records")

    def bit_after(sites, *deleted):
        child = tuple(x for x in sites if x not in deleted)
        return bits[endpoint_key(m, child)]

    for gaps, rank in pure.items():
        sites = coordinates(gaps)
        k = len(sites)
        if k == 1:
            if rank:
                raise ValueError("incorrect singleton rank")
            continue
        rim = [bit_after(sites, j) for j in sites]
        doubles = [i for i in range(k) if rim[i] == rim[(i + 1) % k]]
        if len(doubles) != 1:
            raise ValueError(f"alternation failed for {gaps}")
        i = doubles[0]
        if rank != (i + rim[i]) % k:
            raise ValueError(f"incorrect pure rank for {gaps}")

    tested = 0
    for gaps, bit in bits.items():
        if len(gaps) == 2:
            continue
        sites = coordinates(gaps)
        p, q = sites[:2]
        if bit == bit_after(sites, p, q):
            adjacent = (sites[-1], p) if bit else (q, sites[2])
            if bit_after(sites, *adjacent) != bit:
                raise ValueError(f"endpoint implication failed for {gaps}")
        tested += 1
    return len(pure), len(bits), tested


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("m", type=int)
    parser.add_argument("certificate", type=Path)
    args = parser.parse_args()
    if args.m < 5 or any(args.m % p == 0 for p in range(2, int(args.m**0.5) + 1)):
        parser.error("choose an odd prime circumference")
    raw = gzip.decompress(args.certificate.read_bytes())
    print("pure shapes, endpoint bits, lower implications:", *verify(args.m, raw))
