"""Complete two packed outer halves at even order by monotone reachability."""
import argparse
from collections import defaultdict, deque
import gzip
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "verification"))
from even_certificates import check, necklace_bound


def rotate(w, length):
    return ((w << 1) & ((1 << length) - 1)) | (w >> (length - 1))


def orbit(w, length):
    result = [w]
    v = rotate(w, length)
    while v != w:
        result.append(v)
        v = rotate(v, length)
    return result


def reverse_complement(w, length):
    return int(format(w ^ ((1 << length) - 1), f"0{length}b")[::-1], 2)


def fixed_weight(length, weight):
    """Yield words in increasing order using the next equal-popcount integer."""
    w = (1 << weight) - 1
    while w < (1 << length):
        yield w
        low = w & -w
        bump = w + low
        w = bump | (((bump ^ w) // low) >> 2)


def parity_colors(n):
    phase = {}
    for w in fixed_weight(n, n // 2):
        if w in phase:
            continue
        for i, v in enumerate(orbit(w, n)):
            phase[v] = phase[reverse_complement(v, n)] = i % 2
    return phase


def rotation_capacity(n, membership):
    """Return the least maximum center, variation, count, and any rigidity violation."""
    phase = parity_colors(n)
    mask = (1 << n) - 1
    center = {}
    variation = 0
    ways = 1
    violation = None
    for w in phase:
        if w in center:
            continue
        ring = orbit(w, n)
        blocked = []
        for i, v in enumerate(ring):
            left = (v << 1) & mask
            right = v >> 1
            neighbors = (left, left | 1, right, right | (1 << (n-1)))
            if any(u not in phase and membership(u) for u in neighbors):
                blocked.append(i)
        if not blocked:
            center.update((v, phase[v]) for v in ring)
            ways *= 2
            if len(ring) != 2:
                violation = w
            continue
        for i, start in enumerate(blocked):
            center[ring[start]] = 0
            stop = blocked[(i + 1) % len(blocked)]
            distance = (stop - start) % len(ring) or len(ring)
            variation += distance % 2
            if distance % 2:
                ways *= (distance + 1) // 2
                if distance > 1:
                    violation = w
            for j in range(1, distance):
                v = ring[(start + j) % len(ring)]
                center[v] = phase[v] if distance % 2 else j % 2
    if 2 * sum(center.values()) != len(center) - variation:
        raise AssertionError("rotation capacity disagrees with path reconstruction")
    return center, variation, ways, violation


def middle(n, membership):
    """Return the least central solution in rotation-parity coordinates."""
    m = n + 1
    h = n // 2
    mask = (1 << n) - 1
    phase = parity_colors(n)
    constants = (-2, -1)
    edges = defaultdict(set)
    for weight in (h, h + 1):
        seen = set()
        for w in fixed_weight(m, weight):
            if w in seen:
                continue
            circle = orbit(w, m)
            seen.update(circle)
            windows = [v & mask for v in circle]
            pins = [i for i, v in enumerate(windows) if v not in phase]
            defects = 0
            for i, start in enumerate(pins):
                stop = pins[(i + 1) % len(pins)]
                distance = (stop - start) % len(circle) or len(circle)
                p = membership(windows[start])
                e = p ^ membership(windows[stop]) ^ (distance % 2)
                defects += e
                inside = [windows[(start + j) % len(circle)]
                          for j in range(1, distance)]
                offset = (phase[inside[0]] ^ p ^ 1) if inside else 0
                nodes = [constants[offset], *inside, constants[offset ^ e]]
                for j, (left, right) in enumerate(zip(nodes, nodes[1:])):
                    a, b = (right, left) if offset else (left, right)
                    edges[a].add(b)
                    if j % 2 != p:
                        edges[b].add(a)
            if defects != 1:
                raise ValueError(f"{m}-bit necklace {w} requires {defects} defects")

    predecessor = {constants[1]: None}
    pending = deque([constants[1]])
    while pending:
        u = pending.popleft()
        for v in edges[u]:
            if v not in predecessor:
                predecessor[v] = u
                pending.append(v)
    if constants[0] in predecessor:
        path = ["forced 0"]
        v = predecessor[constants[0]]
        while v != constants[1]:
            path.append(format(v, f"0{n}b"))
            v = predecessor[v]
        path.append("forced 1")
        raise ValueError("incompatible implications: " + " -> ".join(reversed(path)))
    return {w: (w in predecessor) ^ p for w, p in phase.items()}


def read_bitmap(path, n):
    data = path.read_bytes()
    if path.suffix == ".gz":
        data = gzip.decompress(data)
    if len(data) != (2**n + 7) // 8:
        raise ValueError(f"incorrect bitmap size for {path}")
    return data


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("order", type=int)
    parser.add_argument("lower", type=Path)
    upper_choice = parser.add_mutually_exclusive_group()
    upper_choice.add_argument("--upper", type=Path, help="upper half from another bitmap")
    upper_choice.add_argument("--mirror", action="store_true",
                              help="reverse-complement the lower half for the upper half")
    parser.add_argument("--loops-retained", action="store_true")
    args = parser.parse_args()
    n = args.order
    if n < 2 or n % 2:
        parser.error("order must be positive and even")
    lower = read_bitmap(args.lower, n)
    upper = read_bitmap(args.upper, n) if args.upper else lower

    def outer(w):
        if bin(w).count("1") < n // 2:
            data = lower
        elif args.mirror:
            data = lower
            w = reverse_complement(w, n)
        else:
            data = upper
        return (data[w // 8] >> (w % 8)) & 1

    center, variation, ways, violation = rotation_capacity(n, outer)
    result = bytearray(len(lower))
    for w in range(1 << n):
        bit = center[w] if w in center else outer(w)
        if bit and w not in center:
            left = (w << 1) % (1 << n)
            for u in (left, left + 1):
                if u not in center and (u != w or args.loops_retained) and outer(u):
                    raise ValueError(f"prescribed outer words {w} and {u} conflict")
        result[w // 8] |= bit << (w % 8)
    count = sum(bin(byte).count("1") for byte in result)
    target = necklace_bound(n) - int(args.loops_retained)
    try:
        implication_center = middle(n, outer)
    except ValueError as exc:
        if count == target:
            raise ValueError(f"necklace constraints fail at the target size: {exc}")
        raise ValueError(f"capacity gives {count} of {target}, variation {variation}; {exc}")
    if implication_center != center:
        raise ValueError("the two constructions give different least completions")
    if count != target:
        raise ValueError(f"sharp middle layers, but the outer layers yield only {count} of {target}")
    check(n, result, args.loops_retained)
    expected_ways = 2 if n == 2 and args.loops_retained else 1
    if violation is not None or ways != expected_ways:
        raise ValueError(f"sharp result has {ways} completions, expected {expected_ways}")
    if args.mirror and any(center[w] != center[reverse_complement(w, n)] for w in center):
        raise ValueError("least solution failed reverse-complement invariance")
    print(f"order {n}, {len(center)} middle words, {count} selected, variation {variation}, "
          f"{ways} maximum middle completions, every shift verified")


if __name__ == "__main__":
    try:
        main()
    except ValueError as exc:
        sys.exit(str(exc))
