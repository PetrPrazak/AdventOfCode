# https://adventofcode.com/2026/day/2
from typing import Iterable
from pathlib import Path
from collections import Counter
from itertools import product
import time

WAYPOINTS = "roygbv"
WP_LEN = len(WAYPOINTS)
INDICES = {l: i for i, l in enumerate(WAYPOINTS)}


def wp_distance(a, b):
    """ returns distance of waypoints counted forward"""
    d = INDICES[b] - INDICES[a]
    return d if d > 0 else d + WP_LEN


DIST = {(a, b):  wp_distance(a, b) for a, b in product(WAYPOINTS, repeat=2)}
MAX_DIST = {wp: sorted(
    ((DIST[(wp, x)], x) for x in WAYPOINTS if x != wp), reverse=True) for wp in WAYPOINTS}


def part1(program: Iterable[str]) -> int:
    pos, acc = 'r', 0
    for n in program:
        acc += DIST[(pos, n)]
        pos = n
    return acc


def part2(program: Iterable[str]) -> int:
    cnt = Counter(program)
    program_waypoints = set(cnt.keys())
    # find first existing waypoint
    for wp in WAYPOINTS:
        if wp in program_waypoints:
            break
    else:
        return 0
    acc = WP_LEN  # first skip will be on same letter
    while program_waypoints:
        acc += (cnt[wp] - 1) * WP_LEN
        # find next most distant waypoint
        for d, n in MAX_DIST[wp]:
            if n in program_waypoints:
                break
        else:
            break
        acc += d
        program_waypoints.remove(wp)
        wp = n

    return acc


def process(data: list[str]):
    # part 1
    result = part1(data[0])
    print("part 1:", result)
    # part 2
    result = part2(data[0])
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
    # main("test2.txt")
    main()
