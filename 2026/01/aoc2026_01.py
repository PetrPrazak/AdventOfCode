# https://adventofcode.com/2026/day/1
from pathlib import Path
from collections import Counter
from math import prod
import time


def process(data: list[int]):
    c = Counter(data)
    ids = c.most_common()
    # part 1
    result = prod(k for (k, _) in ids[:3])
    print("part 1:", result)
    # part 2
    result = prod(k for (k, _) in ids[-3:])
    print("part 2:", result)


def load_data(fileobj):
    return [int(line.rstrip()) for line in fileobj.readlines()]


def main(file="input.txt"):
    print(file)
    with Path(__file__).parent.joinpath(file).open() as f:
        t1 = time.perf_counter()
        process(load_data(f))
        t2 = time.perf_counter()
        print(f"Finished in {t2 - t1:.3f} s")


if __name__ == "__main__":
    main("test.txt")
    main()
