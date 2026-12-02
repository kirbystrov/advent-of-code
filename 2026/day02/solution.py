"""
Advent of Code 2026 — Day 2: Fulminating Farmland
https://adventofcode.com/2026/day/2

Часть 1: пройти программу как есть и посчитать суммарное расстояние.
Часть 2: жадно переставить буквы так, чтобы каждый шаг давал
         максимально возможное расстояние.
"""

from __future__ import annotations

import sys
from collections import Counter

ORDER = "roygbv"
IDX = {ch: i for i, ch in enumerate(ORDER)}


def distance(pos: int, target: int) -> int:
    """Расстояние от точки pos до следующей точки target по кругу из 6 цветов."""
    d = (target - pos) % 6
    return d if d != 0 else 6


def solve_part1(program: str) -> int:
    pos = 0  # старт на red
    total = 0
    for ch in program:
        target = IDX[ch]
        total += distance(pos, target)
        pos = target
    return total


def solve_part2(program: str) -> int:
    counts = Counter(program)
    pos = 0
    total = 0
    for _ in range(len(program)):
        best_ch = None
        best_i = -1
        best_d = -1
        for ch in ORDER:
            if counts[ch] == 0:
                continue
            i = IDX[ch]
            d = distance(pos, i)
            if d > best_d:
                best_d = d
                best_ch = ch
                best_i = i
        total += best_d
        pos = best_i
        counts[best_ch] -= 1
    return total


def main() -> None:
    program = "".join(sys.stdin.read().split())
    print("Part 1:", solve_part1(program))
    print("Part 2:", solve_part2(program))


if __name__ == "__main__":
    main()