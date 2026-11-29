"""Construct a binary independent set for every even order with exact arithmetic."""
from argparse import ArgumentParser
from debruijn_odd import sine_weights


def construct(n):
    if n < 2 or n % 2:
        raise ValueError("choose an even order of at least two")
    weights, tolerance = sine_weights(n, 2)
    scores = [0]
    for weight in weights:
        scores = [value for score in scores for value in (score - weight, score + weight)]
    signs = [(score > tolerance) - (score < -tolerance) for score in scores]
    colors = bytearray(sign > 0 for sign in signs)
    size = 1 << n
    mask = size // 2 - 1
    visited = bytearray(size)
    zero_words = 0
    for first in range(size):
        if visited[first]:
            continue
        word = first
        zero_orbit = signs[word >> 1] == signs[word & mask] == 0
        color = 0
        while not visited[word]:
            visited[word] = 1
            if zero_orbit:
                colors[word & mask] = color
                color ^= 1
                zero_words += 1
            word = ((word & mask) << 1) | (1 - (word >> (n - 1)))
    selected = bytearray(colors[word >> 1] == 0 and colors[word & mask] == 1
                         for word in range(size))
    return selected, zero_words


def verify(n, selected, zero_words):
    size = 1 << n
    if len(selected) != size:
        raise ValueError("wrong number of words")
    for word, chosen in enumerate(selected):
        if chosen:
            following = (word << 1) % size
            if selected[following] or selected[following + 1]:
                raise ValueError(f"adjacent members at word {word}")
    count = sum(selected)
    if 2*n*count != (n-1)*size + zero_words or 2*n*count < (n-1)*size:
        raise ValueError("count disagrees with the complemented rotation construction")
    return count


if __name__ == "__main__":
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("order", type=int)
    args = parser.parse_args()
    chosen, zeros = construct(args.order)
    print(f"order {args.order}, {verify(args.order, chosen, zeros)} members, "
          f"{zeros} zero-amplitude words")
