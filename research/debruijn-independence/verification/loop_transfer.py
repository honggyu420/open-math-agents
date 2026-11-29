"""Try the two one-block paths that switch between published loop conventions."""
from argparse import ArgumentParser
import gzip
from pathlib import Path
from even_certificates import check


def transfer(n, source):
    """Return a loop-retained optimum, assuming the source is a certified simple optimum."""
    def member(bitmap, word):
        return (bitmap[word // 8] >> (word % 8)) & 1

    size = 1 << n
    for high in (True, False):
        trial = bytearray(source)
        path = []
        for weight in range(n + 1):
            ones = (1 << weight) - 1
            word = ones << (n - weight) if high else ones
            path.append(word)
            trial[word // 8] ^= 1 << (word % 8)
        if any(member(source, word) != (weight % 2 == 0) for weight, word in enumerate(path)):
            continue
        # Every new conflict must touch a newly selected word, whose Hamming
        # weight is odd. Check both predecessors and both successors.
        for word in path[1::2]:
            base = (2 * word) % size
            predecessors = (word >> 1, (word + size) >> 1)
            if any(member(trial, v) for v in (*predecessors, base, base + 1)):
                break
        else:
            return trial, "high" if high else "low"
    raise ValueError("neither straight path works for this source")


if __name__ == "__main__":
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("order", type=int)
    parser.add_argument("simple", type=Path)
    parser.add_argument("--save", type=Path, help="save raw or .gz loop-retained certificate")
    args = parser.parse_args()
    data = args.simple.read_bytes()
    if args.simple.suffix == ".gz":
        data = gzip.decompress(data)
    before = check(args.order, data)
    target, orientation = transfer(args.order, data)
    after = check(args.order, target, loops_retained=True)
    if args.save:
        args.save.write_bytes(gzip.compress(bytes(target), mtime=0) if args.save.suffix == ".gz" else target)
    print(f"order {args.order}: {before} to {after}, {args.order+1} toggles, ones at {orientation} end")
