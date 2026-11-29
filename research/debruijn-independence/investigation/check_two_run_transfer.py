"""Derive the straight-transfer tests from forced words on one- and two-run necklaces."""

from argparse import ArgumentParser
from collections import defaultdict, deque
from functools import cache


def short_run_necklaces(length):
    """Positive run lengths, up to cyclic rotation; all these odd circles are primitive."""
    for ones in range(1, length):
        yield "1" * ones + "0" * (length - ones)
    for a in range(1, length - 2):
        for b in range(1, length - a - 1):
            for c in range(1, length - a - b):
                d = length - a - b - c
                if (a, b) <= (c, d):
                    yield "1" * a + "0" * b + "1" * c + "0" * d


def derive(n):
    if n < 4 or n % 2:
        raise ValueError("n must be even and at least four")
    m = n + 1
    mask = (1 << n) - 1

    @cache
    def forced_selected(word):
        bits = f"{word:0{n}b}"
        pairs = [bits[i:i+2] for i in range(0, n, 2)]
        if "10" in pairs or ("01" in pairs and "10" not in bits):
            return False
        nonzero = [p for p in pairs if p != "00"]
        nonfull = [p for p in pairs if p != "11"]
        if nonzero == sorted(nonzero, reverse=True) or nonfull == sorted(nonfull, reverse=True):
            return True
        if pairs.count("01") != 1:
            return False
        i = pairs.index("01")
        return i == 0 or i == len(pairs)-1 or pairs[i-1] != "00" or pairs[i+1] != "11"

    circles = []
    occurrences = defaultdict(list)
    for circle_id, circle in enumerate(short_run_necklaces(m)):
        doubled = circle + circle
        windows = [int(doubled[i:i+n], 2) for i in range(m)]
        circles.append(windows)
        for i, w in enumerate(windows):
            occurrences[w].append((circle_id, i))

    # Bit j encodes the maximum pattern selecting odd offsets from j.
    full = (1 << m) - 1
    selects = [sum(1 << j for j in range(m) if ((i - j) % m) % 2) for i in range(m)]
    domains = [full] * len(circles)
    fixed = {}
    queue = deque()

    def pin(word, value):
        if word in fixed:
            if fixed[word] != value:
                raise ValueError(f"conflicting pins at {word}")
            return
        fixed[word] = value
        queue.append((word, value))

    for w in occurrences:
        if forced_selected(w):
            pin(w, 1)
        neighbors = (w >> 1, (w >> 1) | (1 << (n-1)), (w << 1) & mask, ((w << 1) & mask) | 1)
        if any(forced_selected(y) for y in neighbors if y != w):
            pin(w, 0)

    while queue:
        w, selected = queue.popleft()
        for circle_id, i in occurrences[w]:
            old = domains[circle_id]
            new = old & (selects[i] if selected else full ^ selects[i])
            if not new:
                raise ValueError(f"inconsistent necklace {circle_id}")
            if old == new:
                continue
            domains[circle_id] = new
            for j, v in enumerate(circles[circle_id]):
                support = new & selects[j]
                if support == 0 or support == new:
                    pin(v, int(support != 0))

    # The other half of the flip tests follows by applying this to reverse complement.
    unresolved = [t for t in range(1, n-1, 2) if fixed.get(2 * ((1 << t) - 1)) != 0]
    forced_selected.cache_clear()
    if unresolved:
        raise ValueError(f"unproved zero-run tests at weights {unresolved}")
    print(f"n={n}: {len(circles)} circles, {len(fixed)} fixed memberships, all transfer tests proved", flush=True)


if __name__ == "__main__":
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("orders", nargs="+", type=int)
    for order in parser.parse_args().orders:
        derive(order)
