"""Verify two whole-graph certificates and replay their odd-run Hall obstructions."""

from math import gcd
from pathlib import Path


def read_sharp(n, name):
    data = (Path(__file__).resolve().parents[1] / "certificates" / name).read_bytes()
    assert len(data) == (1 << n) // 8
    raw = {w for w in range(1 << n) if data[w // 8] & (1 << (w % 8))}
    mask = (1 << n) - 1
    assert all(v == w or v not in raw for w in raw
               for v in ((2*w) & mask, (2*w+1) & mask))
    necklaces = sum(1 << gcd(n+1, j) for j in range(n+1)) // (n+1)
    assert len(raw) == 1 + (1 << (n-1)) - necklaces // 4
    if int("01"*(n//2), 2) not in raw:
        raw = {int(format(w, f"0{n}b")[::-1], 2) for w in raw}
    return raw


def canonical(word):
    return min(word[i:] + word[:i] for i in range(len(word)))


def incident(word):
    for i, bit in enumerate(word):
        window = word[i+1:] + word[:i]
        if ((len(window) - len(window.lstrip("1"))) % 2 and
                (len(window) - len(window.rstrip("0"))) % 2):
            yield int(window, 2), canonical(window + str(1 - int(bit)))


if __name__ == "__main__":
    small = read_sharp(8, "binary-8-sparse-rc.bits")
    for necklace, word in [("011011011", "10110110"), ("001001001", "10010010")]:
        assert {w for w, _ in incident(necklace)} == {int(word, 2)} <= small
    large = read_sharp(18, "binary-18.bits")
    leaves = ("0010011001110010111", "0011001110110111011")
    target = "0010011001110110111"
    assert canonical(leaves[0]) != canonical(leaves[1])
    for leaf in leaves:
        assert {v for w, v in incident(leaf) if w not in large} == {canonical(target)}
    pending = [canonical(target)]
    seen = set(pending)
    shared = set()
    words = set()
    while pending:
        circle = pending.pop()
        words.update(int(circle[i+1:] + circle[:i], 2) for i in range(len(circle)))
        for w, dest in incident(circle):
            shared.add(w)
            if dest not in seen:
                seen.add(dest)
                pending.append(dest)
    assert (len(seen), len(shared), len(words)) == (8, 12, 140)
    assert (len(shared & large), len(words & large)) == (7, 65)
    mask = {i for i in range(19) if leaves[0][i] + leaves[0][(i+1) % 19] == "10"}
    for j in range(1, 19):
        discrepancy = mask ^ {(i+j) % 19 for i in mask}
        assert all(not discrepancy <= {(i+k) % 19 for k in range(3)} for i in range(19))
    print("Verified two sharp whole-graph certificates and both Hall obstructions.")
