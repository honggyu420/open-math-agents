"""Locate every unsaturated order-32 circle without enumerating all 33-bit necklaces."""
import argparse
from collections import Counter
from itertools import product
from pathlib import Path

from check_forest_order32_delta import HERE, MASK, PRIOR_SIMPLE, UPPER_SIMPLE, prior_membership, read_delta
from check_repeated_fibers import letters, primitive_gap_lists, rotations


def primitive_losses(prior, flips):
    """Check primitive-mask circles losing incidences relative to the archived set."""
    high = 1 << 32
    circle_mask = 2 * high - 1

    def rotate(x, steps=1):
        return ((x << steps) & circle_mask) | (x >> (33 - steps))

    changes = {}
    for w in flips:
        sign = -1 if prior(w, False) else 1
        changes[w] = changes[w | high] = sign
    losses = Counter()
    while changes:
        start, net = changes.popitem()
        w = rotate(start)
        while w != start:
            net += changes.pop(w, 0)
            w = rotate(w)
        if net >= 0:
            continue
        marks = start & ~rotate(start)
        if rotate(marks, 3) == marks or rotate(marks, 11) == marks:
            continue
        inside = 0
        w = start
        for _ in range(33):
            window = w & MASK
            inside += prior(window, False) ^ (window in flips)
            w = rotate(w)
        assert inside <= 16
        if inside < 16:
            losses[16 - inside] += 1
    return losses


def verify(path):
    prior = prior_membership()
    flips = read_delta(path)
    gain = sum(-1 if prior(w,False) else 1 for w in flips)
    size = PRIOR_SIMPLE + gain
    exact_loss = 2*(UPPER_SIMPLE-size)
    observed = count = repeated = 0
    for period in (3,11):
        blocks = 33//period
        for gaps in primitive_gap_lists(period):
            alphabet = letters(gaps)
            short = deficient = mask_loss = 0
            for decoration in product(range(len(alphabet)), repeat=blocks):
                orbit = rotations(decoration)
                if decoration != min(orbit):
                    continue
                true_period = period*len(orbit)
                raw = ''.join(alphabet[j] for j in decoration)
                word = int(raw,2)
                inside = 0
                for _ in range(true_period):
                    w = word & MASK
                    inside += prior(w,False) ^ (w in flips)
                    word = ((word<<1)&((1<<33)-1)) | (word>>32)
                loss = true_period//2-inside
                assert loss >= 0
                repeated += 1
                short += int(loss==1)
                deficient += int(loss>0)
                mask_loss += loss
            if mask_loss:
                name = min(rotations(tuple(gaps)))
                print(f'primitive gaps {name}, deficient {deficient:,}, '
                      f'one short {short:,}, total missing incidences {mask_loss:,}')
            observed += mask_loss
            count += deficient
    if observed < exact_loss:
        losses = primitive_losses(prior, flips)
        for loss, number in sorted(losses.items()):
            print(f'primitive-mask circles {loss} short: {number:,}')
            observed += loss * number
            count += number
    assert observed == exact_loss, (observed,exact_loss)
    print(f'{repeated:,} repeated-mask circles checked, {count:,} deficient circles in total; '
          f'all {observed:,} missing incidences accounted for. Every other circle is sharp.')


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('delta',nargs='?',type=Path,default=HERE/'forest-order32-lazy-delta.bin.gz')
    verify(parser.parse_args().delta)
