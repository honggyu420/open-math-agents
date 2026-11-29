"""Check the weight-one endpoint proof from explicit omission words and patterns."""
import argparse


def windows(circle):
    m = len(circle)
    doubled = circle * 2
    return [doubled[i+1:i+m] for i in range(m)]


def pattern(m, defect):
    return [((i-defect-1) % m) % 2 for i in range(m)]


def paired(word):
    return all(word[i] == word[i+1] for i in range(0, len(word), 2))


class Circle:
    def __init__(self, n, b, c):
        d = n-b-c
        assert min(b, c, d) >= 1
        self.words = windows("1" + "0"*b + "1"*c + "0"*d)
        assert len(set(self.words)) == n+1
        self.indices = {"F": 0, "P": b, "U": b+1, "V": b+c, "Q": b+c+1}

    def word(self, position):
        return self.words[self.indices[position]]

    def infer(self, known, inputs, outputs):
        """Test the claimed implications against every sharp cycle pattern."""
        required = {self.indices[name]: known[self.word(name)] for name in inputs}
        m = len(self.words)
        choices = [pattern(m, i) for i in range(m)]
        valid = [row for row in choices if all(row[i] == v for i, v in required.items())]
        assert valid
        for name, v in outputs.items():
            assert all(row[self.indices[name]] == v for row in valid)
            assert known.setdefault(self.word(name), v) == v


def check(n):
    assert n >= 4 and n % 2 == 0
    base = windows("1" + "0"*n)
    # Reverse the linear windows and verify the reduction to the nearer endpoint.
    for p in range(1, n, 2):
        proof = dict(zip(base, pattern(n+1, p)))
        reverse = dict(zip(base, pattern(n+1, n-p)))
        assert all(proof[w] == reverse[w[::-1]] for w in base)
        a = "01" + "0"*(n-2)
        assert bool(proof[a] and proof[a[::-1]]) == (1 < p < n-1)

    for p in range(3, n//2+1, 2):
        known = dict(zip(base, pattern(n+1, p)))
        e, o = p-1, p
        if 2*p == n:
            ring = Circle(n, e, 1)
            assert known[ring.word("F")] == known[ring.word("V")] == 0
            ring.indices["last"] = n
            ring.infer(known, "FV", {"Q": 1, "last": 1})
            first, last = ring.word("Q"), ring.word("last")
            assert first != last and last[1:] == first[:-1]
            continue

        def even(b, c):
            ring = Circle(n, b, c)
            f = ring.word("F")
            if b == e:
                assert paired(f)
                assert known.setdefault(f, 1) == 1
            else:
                assert paired(f[1:-1]) and not paired(f)
                assert known.setdefault(f, 0) == 0
            assert known[ring.word("V")] == 1
            ring.infer(known, "FV", {"P": 1, "U": 0, "Q": 0})

        for b in (e, o):
            ring = Circle(n, b, 1)
            assert (known[ring.word("F")], known[ring.word("V")]) == (int(b == o), 0)
            ring.infer(known, "FV", {"Q": 1})
            even(b, 2)

        for c in range(3, n-p+1, 2):
            ring = Circle(n, e, c)
            assert known[ring.word("U")] == 1 and known[ring.word("V")] == 0
            ring.infer(known, "UV", {"Q": 1})
            if c == n-p:
                last = ring.word("Q")
                assert last == "1" + "0"*e + "1"*c
                assert paired(last[1:-1]) and not paired(last)
                break
            even(e, c+1)
            ring = Circle(n, o, c)
            assert known[ring.word("P")] == known[ring.word("V")] == 0
            ring.infer(known, "PV", {"Q": 1})
            even(o, c+1)
    print(f"order {n}, all {n//2} possible defect patterns checked")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("orders", nargs="+", type=int)
    for order in parser.parse_args().orders:
        check(order)
