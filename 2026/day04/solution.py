"""
Advent of Code 2026 — Day 4: Perilous Pier
https://adventofcode.com/2026/day/4

Часть 1: сумма минимальных периодов по каждой строке.
Часть 2: минимальный период одной большой строки (склейка всего ввода).

Идея: перебираем период p от 1 до n. Для каждой позиции i смотрим
символ s[i] и его «слот» i % p. Все известные (не '?') символы одного
слота должны совпадать — тогда период p подходит.
"""

from __future__ import annotations

import sys


def valid(p: int, s: str, n: int) -> bool:
    """Проверяет, годится ли период p для строки s (символы '?' — wildcard)."""
    # Если p > n/2, в каждом слоте максимум 2 позиции: i и i+p.
    if p > n - p:
        for i in range(n - p):
            a = s[i]
            if a == "?":
                continue
            b = s[i + p]
            if b != "?" and a != b:
                return False
        return True

    last: dict[int, str] = {}
    for i, ch in enumerate(s):
        if ch == "?":
            continue
        r = i % p
        old = last.get(r)
        if old is None:
            last[r] = ch
        elif old != ch:
            return False
    return True


def min_period(s: str) -> int:
    n = len(s)
    for p in range(1, n + 1):
        if valid(p, s, n):
            return p
    return n


def solve_part1(lines: list[str]) -> int:
    return sum(min_period(line) for line in lines if line)


def solve_part2(joined: str) -> int:
    return min_period(joined)


def main() -> None:
    data = sys.stdin.read()
    lines = [ln.strip() for ln in data.splitlines() if ln.strip()]
    joined = "".join(data.split())
    print("Part 1:", solve_part1(lines))
    print("Part 2:", solve_part2(joined))


if __name__ == "__main__":
    main()