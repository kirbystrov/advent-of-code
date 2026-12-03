"""
Advent of Code 2026 — Day 3: Foggy Forest
https://adventofcode.com/2026/day/3

Часть 1: квадраты, выровненные по сетке.
Часть 2: квадраты под любым углом (через перебор диагоналей).

Идея: каждая строка решётки хранится как битовая маска (столбцы = биты).
Пересечение масок даёт общие столбцы, сдвиги — смещения по горизонтали.
"""

from __future__ import annotations

import sys


def rows_to_masks(grid: list[str]) -> list[int]:
    """Каждая строка решётки → битовая маска, где бит c = 1, если grid[r][c] == '#'."""
    masks = []
    for line in grid:
        mask = 0
        for c, ch in enumerate(line):
            if ch == "#":
                mask |= 1 << c
        masks.append(mask)
    return masks


def solve_part1(grid: list[str]) -> int:
    """Количество квадратов, выровненных по сетке."""
    h = len(grid)
    rows = rows_to_masks(grid)

    total = 0
    for i in range(h):
        for j in range(i + 1, h):
            d = j - i
            common = rows[i] & rows[j]
            # пары столбцов c и c+d, где обе клетки — деревья
            total += (common & (common >> d)).bit_count()
    return total


def solve_part2(grid: list[str]) -> int:
    """Количество квадратов под любым углом (включая выровненные)."""
    H = len(grid)
    W = max(len(line) for line in grid)
    rows = rows_to_masks(grid)

    def shift(mask: int, off: int) -> int:
        return mask >> off if off >= 0 else mask << (-off)

    diag_count = 0

    # (dr, dc) — вектор диагонали p → q.
    # Берём «половину» направлений, чтобы каждая диагональ считалась один раз.
    for dr in range(H):
        for dc in range(-W + 1, W):
            if dr == 0 and dc <= 0:
                continue
            if (dr + dc) & 1:
                continue

            off_q = dc
            off_u = (dc + dr) // 2
            off_w = (dc - dr) // 2
            r_u = (dr - dc) // 2
            r_w = (dr + dc) // 2

            rmin = max(0, -dr, -r_u, -r_w)
            rmax = min(H - 1, H - 1 - dr, H - 1 - r_u, H - 1 - r_w)
            if rmin > rmax:
                continue

            for r in range(rmin, rmax + 1):
                mask = rows[r]
                mask &= shift(rows[r + dr], off_q)
                if not mask:
                    continue
                mask &= shift(rows[r + r_u], off_u)
                if not mask:
                    continue
                mask &= shift(rows[r + r_w], off_w)
                if mask:
                    diag_count += mask.bit_count()

    # у каждого квадрата 2 диагонали
    return diag_count // 2


def main() -> None:
    grid = [line.rstrip("\n") for line in sys.stdin if line.strip()]
    if not grid:
        return
    print("Part 1:", solve_part1(grid))
    print("Part 2:", solve_part2(grid))


if __name__ == "__main__":
    main()