"""Check a sparse change of the order-32 circular descent-mask solution."""
import gzip
from pathlib import Path

HERE = Path(__file__).resolve().parent
N = 32
HIGH = 1 << N
CIRCLE_MASK = 2 * HIGH - 1
VISIBLE = HIGH - 2


def rotations(start):
    result = []
    word = start
    while not result or word != start:
        result.append(word)
        word = ((2 * word) & CIRCLE_MASK) | (word >> N)
    return result


def multiplicity(mask):
    """Number of 32-bit words with this visible descent mask."""
    ways = [1, 1]
    for position in range(N-1, 0, -1):
        want = bool(mask & (1 << position))
        ways = [sum(ways[a] for a in (0, 1) if (a > b) == want)
                for b in (0, 1)]
    return sum(ways)


def verify(path):
    fib = [1, 2]
    while len(fib) < N:
        fib.append(sum(fib[-2:]))
    bitmap = gzip.decompress((HERE.parent / 'certificates' / 'descent-32.bits.gz').read_bytes())
    entries = list(map(int, path.read_text().split()))
    changed = set(entries)
    assert len(entries) == len(changed)
    affected = set()
    added = removed = 0

    def before(d):
        rank = sum(fib[N-1-j] for j in range(1, N) if d & (1 << j))
        return (bitmap[rank // 8] >> (rank % 8)) & 1

    for d in changed:
        assert d & VISIBLE == d and not d & (d << 1) and d & (d-1)
        size = multiplicity(d)
        if before(d):
            removed += size
        else:
            added += size
        for hidden in (0, 1, HIGH):
            c = d | hidden
            if not c & (((2*c) & CIRCLE_MASK) | (c >> N)):
                affected.add(min(rotations(c)))

    for c in affected:
        words = rotations(c)
        phase = [before(z & VISIBLE) ^ ((z & VISIBLE) in changed) for z in words]
        assert sum(phase) == len(words)//2
        assert all(not (a and b) for a, b in zip(phase, phase[1:]+phase[:1]))
    assert added == removed
    print(f'{len(changed):,} visible masks changed, {len(affected):,} circular masks checked, '
          f'{added:,} binary words added, {removed:,} removed.')


if __name__ == '__main__':
    import argparse
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('trade', nargs='?', type=Path,
                        default=HERE/'forest-order32-quotient-trade.txt')
    verify(parser.parse_args().trade)
