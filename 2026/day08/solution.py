"""
Advent of Code 2026 — Day 8: Word Pass
https://adventofcode.com/2026/day/8

Часть 1: наращиваем строку, пока не покроем нужный диапазон.
Часть 2: password start += 1e14; считаем символы по одному,
         рекурсивно восстанавливая источник каждого символа.
"""

from __future__ import annotations

import math
import sys

OFFSET = 100_000_000_000_000


def parse_input(text: str) -> tuple[str, int, int]:
    seed = start = length = None
    for line in text.splitlines():
        line = line.strip()
        if not line:
            continue
        low = line.lower()
        if low.startswith("seed"):
            seed = line.split(":", 1)[1].strip()
        elif "password start" in low:
            start = int(line.split(":", 1)[1].strip())
        elif "password length" in low:
            length = int(line.split(":", 1)[1].strip())
    if seed is None or start is None or length is None:
        raise ValueError("Не удалось распарсить вход")
    return seed, start, length


def solve_part1(seed: str, start: int, length: int) -> str:
    need = start + length - 1
    s = seed
    n = 1
    while len(s) < need:
        i = n - 1
        chunk = s[i:i + n]
        s = s + chunk[::-1]
        n += 1
    return s[start - 1:start - 1 + length]


def char_at(seed: str, pos: int) -> str:
    """0-based символ pos в итоговой строке после достаточного числа шагов."""
    n = len(seed)
    if pos < n:
        return seed[pos]

    m = pos - n
    k = int(math.isqrt(2 * m))
    while n + k * (k + 1) // 2 <= pos:
        k += 1
    while k > 0 and n + (k - 1) * k // 2 > pos:
        k -= 1

    L_prev = n + (k - 1) * k // 2
    within = pos - L_prev
    src_pos = (k - 1) + (k - 1 - within)
    return char_at(seed, src_pos)


def solve_part2(seed: str, start: int, length: int) -> str:
    start += OFFSET
    return "".join(char_at(seed, start - 1 + i) for i in range(length))


def main() -> None:
    sys.setrecursionlimit(10000)
    seed, start, length = parse_input(sys.stdin.read())
    print("Part 1:", solve_part1(seed, start, length))
    print("Part 2:", solve_part2(seed, start, length))


if __name__ == "__main__":
    main()