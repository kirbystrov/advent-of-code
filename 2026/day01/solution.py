"""
Advent of Code 2026 — Day 1: Dusty Shed
https://adventofcode.com/2026/day/1
"""

from __future__ import annotations

import sys
from collections import Counter
from math import prod


def solve_part1(ids: list[int]) -> int:
    top3 = Counter(ids).most_common(3)
    return prod(value for value, _count in top3)


def solve_part2(ids: list[int]) -> int:
    least3 = Counter(ids).most_common()[-3:]
    return prod(value for value, _count in least3)


def main() -> None:
    ids = list(map(int, sys.stdin.read().split()))
    print("Part 1:", solve_part1(ids))
    print("Part 2:", solve_part2(ids))


if __name__ == "__main__":
    main()