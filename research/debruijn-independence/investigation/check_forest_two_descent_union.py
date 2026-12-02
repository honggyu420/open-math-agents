"""Bound words outside the union of two published order-32 descent rules."""
import gzip
from functools import lru_cache
from itertools import product
from pathlib import Path

from check_repeated_fibers import letters, primitive_gap_lists, rotations

HERE = Path(__file__).resolve().parent
HIGH = 1 << 32
CIRCLE_MASK = 2 * HIGH - 1


def rotate(word, shift=1):
    return ((word << shift) & CIRCLE_MASK) | (word >> (33-shift))


def descents(word):
    return word & ~rotate(word)


def verify():
    bits = gzip.decompress((HERE.parent/'certificates'/'descent-32.bits.gz').read_bytes())
    changed = set(map(int, (HERE/'forest-order32-quotient-trade.txt').read_text().split()))
    fib = [1, 2]
    while len(fib) < 32:
        fib.append(sum(fib[-2:]))

    @lru_cache(maxsize=None)
    def jointly_missing(visible):
        rank = sum(fib[31-j] for j in range(1, 32) if visible & (1 << j))
        return not bits[rank//8] & (1 << (rank%8)) and visible not in changed

    incidences = single = lifts = 0
    for period in (3, 11):
        copies = 33 // period
        for gaps in primitive_gap_lists(period):
            alphabet = letters(gaps)
            for decoration in product(range(len(alphabet)), repeat=copies):
                orbit = rotations(decoration)
                e = len(orbit)
                if e == 1 or decoration != min(orbit):
                    continue
                word = int(''.join(alphabet[k] for k in decoration), 2)
                missing = [None] * period
                repeat_siblings = [0] * period
                for j in range(period*e):
                    residue = j % period
                    absent = jointly_missing(descents(word) & (HIGH-2))
                    assert missing[residue] is None or missing[residue] == absent
                    missing[residue] = absent
                    other = descents(word ^ HIGH)
                    if rotate(other, 3) == other or rotate(other, 11) == other:
                        repeat_siblings[residue] += 1
                    word = rotate(word)
                gain = (e-1) // 2
                lifts += 1
                incidences += gain * sum(missing)
                single += sum(max(0, gain-s) for absent, s in zip(missing, repeat_siblings)
                              if absent)
    print(f'{lifts:,} lifts, at least {incidences:,} outside incidences, '
          f'at least {single:,} with a primitive-mask sibling, '
          f'at least {(incidences+single+1)//2:,} distinct outside words.')


if __name__ == '__main__':
    verify()
