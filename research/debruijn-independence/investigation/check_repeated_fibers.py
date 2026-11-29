"""Build the simultaneous sharp patterns on all nonempty repeated descent masks."""
import argparse
import sys
from functools import cache
from itertools import product
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from debruijn_odd import generate


def rotations(word):
    return {word[i:] + word[:i] for i in range(len(word))}


@cache
def decoration_coloring(q, alphabet):
    if alphabet == 1:
        return [0]
    # Remove the special simple constant to recover the sharp directed cut.
    chosen = generate(q, alphabet)
    chosen[0] = 0
    modulus = alphabet ** (q - 1)
    color = [0] * modulus
    for word, member in enumerate(chosen):
        if member:
            color[word % modulus] = 1
    for word, member in enumerate(chosen):
        assert bool(member) == (color[word // alphabet] == 0 and color[word % modulus] == 1)
    return color


def primitive_gap_lists(p):
    for mask in product((0, 1), repeat=p):
        if not any(mask) or any(mask[i] and mask[(i+1) % p] for i in range(p)):
            continue
        orbit = rotations(mask)
        if len(orbit) != p or mask != min(orbit):
            continue
        marks = [i for i, b in enumerate(mask) if b]
        yield [right - left for left, right in zip(marks, marks[1:] + [marks[0]+p])]


def letters(gaps):
    # Block starts immediately after a distinguished 1->0 bond and ends at the
    # 1 of its next copy. The first and last bits are always 0 and 1.
    return [''.join('0'*k + '1'*(g-k) for k, g in zip(choices, gaps))
            for choices in product(*(range(1, g) for g in gaps))]


def block_colors(decorations, alphabet):
    q = len(decorations)
    color = decoration_coloring(q, alphabet)
    ans = []
    for j in range(q):
        index = 0
        for letter in decorations[j+1:] + decorations[:j]:
            index = index * alphabet + letter
        ans.append(color[index])
    return ans


def rotation_minimum(word, length):
    best, offset, mask = word, 0, (1 << length) - 1
    for k in range(1, length):
        word = ((word << 1) & mask) | (word >> (length-1))
        if word < best:
            best, offset = word, k
    return best, offset


def check_interfaces(m, decisions, repeated):
    # Store the first pin as 2*site+value. After checking a second pin, a
    # sentinel makes any further pin a failure. The other binary completion
    # has primitive mask whenever its necklace is absent from 'repeated'.
    first = {}
    for window, value in decisions.items():
        for last in (0, 1):
            word, offset = rotation_minimum(2*window+last, m)
            if word in repeated:
                continue
            site = m-1-offset
            if word not in first:
                first[word] = 2*site + value
            else:
                old = first[word]
                assert old >= 0, 'three pins on a primitive necklace'
                prev, bit = divmod(old, 2)
                assert (site-prev) % m in (1, m-1) and bit != value
                first[word] = -1
    pairs = sum(item < 0 for item in first.values())
    return len(first), pairs


def build(m, only=None, variants=None):
    if m < 3 or m % 2 == 0:
        raise ValueError('expected an odd circular length of at least 3')
    n = m - 1
    decisions = {}
    repeated = set()
    necklaces = incidences = centers = 0
    for p in range(3, m, 2):
        if m % p:
            continue
        q = m // p
        for gaps in primitive_gap_lists(p):
            mask_name = min(rotations(''.join('0'*(g-1)+'1' for g in gaps)))
            if only is not None and mask_name not in only:
                continue
            start, flip, right = (variants or {}).get(mask_name, (0, 0, 0))
            if not 0 <= start < len(gaps) or flip not in (0, 1) or right not in (0, 1):
                raise ValueError(f'invalid phase variant for {mask_name}')
            gaps = gaps[start:] + gaps[:start]
            centers += 1
            blocks = letters(gaps)
            for decoration in product(range(len(blocks)), repeat=q):
                orbit = rotations(decoration)
                if decoration != min(orbit):
                    continue
                e = len(orbit)
                words = ''.join(blocks[j] for j in decoration)
                repeated.add(rotation_minimum(int(words, 2), m)[0])
                colors = [value ^ flip for value in block_colors(decoration, len(blocks))]
                equal = [j for j in range(e) if colors[j] == colors[(j+1) % e]]
                assert len(equal) == 1
                values = [colors[i // p] ^ (i % p % 2) for i in range(p*e)]
                j = equal[0]
                if colors[j]:
                    index = ((j+1)*p) % (e*p) if right else (j+1)*p-1
                    values[index] = 0
                assert sum(values) == (e*p-1) // 2
                assert not any(b and values[(i+1)%len(values)] for i, b in enumerate(values))
                for i, b in enumerate(values):
                    window = int((words*2)[i+1:i+m], 2)
                    assert decisions.setdefault(window, b) == b, 'conflicting binary completions'
                necklaces += 1
                incidences += sum(values)
    selected = {x for x, b in decisions.items() if b}
    for x in selected:
        head = (2*x) % (1 << n)
        assert all(y == x or y not in selected for y in (head, head+1)), 'selected shift neighbors'
    return decisions, repeated, centers, necklaces, incidences


def check(m, interfaces=False):
    decisions, repeated, centers, necklaces, incidences = build(m)
    selected = sum(decisions.values())
    print(f'm={m}, {centers} repeated mask classes, {necklaces} sharp binary necklaces, '
          f'{incidences} selected incidences, {selected} of {len(decisions)} distinct words selected')
    if interfaces:
        neighbors, pairs = check_interfaces(m, decisions, repeated)
        print(f'{neighbors} primitive binary neighbors, {pairs} with two adjacent opposite pins')


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('m', type=int, nargs='+')
    parser.add_argument('--interfaces', action='store_true', help='also enumerate the primitive neighbor necklaces')
    args = parser.parse_args()
    for m in args.m:
        check(m, args.interfaces)
