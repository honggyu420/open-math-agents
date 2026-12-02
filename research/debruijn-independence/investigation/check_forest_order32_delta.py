"""Verify the incremental order-32 certificate against the archived descent repair."""
import argparse
import gzip
from pathlib import Path

HERE = Path(__file__).resolve().parent
CERTIFICATES = HERE.parent / "certificates"
N = 32
MASK = (1 << N) - 1
PRIOR_SIMPLE = 2_082_402_558
UPPER_SIMPLE = 2_082_408_355


def read_delta(path):
    """Increasing uint32 words, encoded as unsigned LEB128 gaps starting at -1."""
    previous = -1
    gap = 0
    shift = 0
    words = set()
    for b in gzip.decompress(path.read_bytes()):
        gap |= (b & 127) << shift
        if b & 128:
            shift += 7
            assert shift <= 28
            continue
        assert gap > 0 and (not shift or b > 0)
        previous += gap
        assert previous <= MASK
        words.add(previous)
        gap = shift = 0
    assert shift == 0
    return words


def prior_membership():
    fib = [1, 2]
    for _ in range(N - 2):
        fib.append(sum(fib[-2:]))
    bitmap = gzip.decompress((CERTIFICATES / "descent-32.bits.gz").read_bytes())
    assert len(bitmap) == (fib[N-1]+7)//8
    ranks = []
    for byte_index in range(4):
        row = []
        for byte in range(256):
            row.append(sum(fib[N-1-k] for k in range(8*byte_index, 8*byte_index+8)
                           if 0 < k < N and byte & (1 << (k % 8))))
        ranks.append(row)
    raw_prior = gzip.decompress((CERTIFICATES / "descent-32-repair.txt.gz").read_bytes())
    lines = raw_prior.splitlines()
    assert all(len(line) == N and set(line) <= {48,49} for line in lines)
    patch = {int(line, 2) for line in lines}
    assert len(patch) == len(lines)

    def selected(word, loops):
        d = word & ~(word << 1) & (MASK-1)
        if d:
            rank = (ranks[0][d & 255] + ranks[1][(d >> 8) & 255] +
                    ranks[2][(d >> 16) & 255] + ranks[3][d >> 24])
            initial = bool(bitmap[rank // 8] & (1 << (rank % 8)))
        else:
            initial = (bin(word).count("1") % 2) == int(loops)
        return initial ^ (word in patch)

    return selected


def verify(path):
    prior = prior_membership()
    flips = read_delta(path)
    for loops in (False, True):
        added = 0
        for w in flips:
            if prior(w, loops):
                continue
            added += 1
            left = (w << 1) & MASK
            right = w >> 1
            for neighbor in (left, left+1, right, right+(1 << (N-1))):
                if loops or w != neighbor:
                    assert not (prior(neighbor, loops) ^ (neighbor in flips)), (w, neighbor)
        removed = len(flips) - added
        gain = added - removed
        size = PRIOR_SIMPLE - int(loops) + gain
        gap = UPPER_SIMPLE - int(loops) - size
        print(f'{"loop-retained" if loops else "simple"}: {added:,} added, {removed:,} removed, '
              f'gain {gain:,}, size {size:,}, upper-bound gap {gap:,}')


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("delta", nargs="?", type=Path,
                        default=HERE / "forest-order32-lazy-delta.bin.gz")
    verify(parser.parse_args().delta)
