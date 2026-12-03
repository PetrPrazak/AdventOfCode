# https://adventofcode.com/2026/day/3
from pathlib import Path
from itertools import product
import time

type Point = tuple[int, int]
type Trees = set[Point]


def check_square(trees: Trees, tree: Point, size: int) -> bool:
    x, y = tree
    return (x+size, y) in trees and (x, y+size) in trees and (x+size, y+size) in trees


def part1(trees: Trees, max_size: int) -> int:
    return sum(check_square(trees, tree, size)
               for tree in trees
               for size in range(1, max_size))


def check_square_rotated(trees: Trees, tree1: Point, tree2: Point) -> bool:
    row1, col1 = tree1
    row2, col2 = tree2
    dr, dc = row2 - row1, col2 - col1
    if dr < 0 or dc <= 0:
        return False
    # check if there are perpendicular points
    t1 = (row1 + dc, col1 - dr)
    t2 = (row2 + dc, col2 - dr)
    return t1 in trees and t2 in trees


def part2(trees: Trees) -> int:
    return sum(check_square_rotated(trees, a, b) for a, b in product(trees, repeat=2))


def process(data: list[str]):
    trees = set((row, col)
                for row, line in enumerate(data)
                for col, piece in enumerate(line)
                if piece == '#')
    max_size = min(len(data), len(data[0]))
    # part 1
    result = part1(trees, max_size)
    print("part 1:", result)
    # part 2
    result = part2(trees)
    print("part 2:", result)


def load_data(fileobj):
    return [line.rstrip() for line in fileobj.readlines()]


def main(file="input.txt"):
    print(file)
    with Path(__file__).parent.joinpath(file).open() as f:
        t1 = time.perf_counter()
        process(load_data(f))
        t2 = time.perf_counter()
        print(f"Finished in {t2 - t1:.3f} s")


if __name__ == "__main__":
    # main("test.txt")
    main()
