
"""
Advent of Code 2026 — Day 7: Lava Flows

Part 1: координаты SHOVEL.
Part 2: координаты X.

Part 1 решается распространением известных координат.
Part 2 решается как общая система линейных уравнений.
"""

from __future__ import annotations

import sys
from fractions import Fraction

import numpy as np


def parse_coord(s: str) -> tuple[int, int]:
    x, y = s.split(",")
    return int(x), int(y)


def format_half(c: int) -> str:
    """c — удвоенная координата."""
    f = Fraction(c, 2)
    return str(f.numerator) if f.denominator == 1 else f"{f.numerator}/{f.denominator}"


def parse_rules(text: str):
    known: dict[str, tuple[int, int]] = {}
    rules: list[tuple] = []

    for line in text.splitlines():
        line = line.strip()
        if not line:
            continue

        if " is at " in line:
            name, rest = line.split(" is at ", 1)
            x, y = parse_coord(rest.strip())
            known[name.strip()] = (2 * x, 2 * y)

        elif " is between " in line:
            name, rest = line.split(" is between ", 1)
            a, b = rest.split(" and ")
            rules.append(("between", name.strip(), a.strip(), b.strip()))

        elif " from " in line:
            name, rest = line.split(" is ", 1)
            offset_str, base = rest.split(" from ")
            dx, dy = parse_coord(offset_str.strip())
            rules.append(("offset", name.strip(), base.strip(), dx, dy))

        else:
            raise ValueError(f"Неизвестная строка: {line!r}")

    return known, rules


def resolve(
    known: dict[str, tuple[int, int]],
    rules: list[tuple],
    target: str
) -> tuple[int, int]:

    while target not in known:
        changed = False
        remaining = []

        for rule in rules:
            kind = rule[0]

            if kind == "offset":
                _, name, base, dx, dy = rule

                if name in known:
                    continue

                if base in known:
                    bx, by = known[base]
                    known[name] = (bx + 2 * dx, by + 2 * dy)
                    changed = True
                else:
                    remaining.append(rule)

            elif kind == "between":
                _, name, a, b = rule

                # name = (a + b) / 2
                if name not in known and a in known and b in known:
                    ax, ay = known[a]
                    bx, by = known[b]
                    known[name] = (
                        (ax + bx) // 2,
                        (ay + by) // 2
                    )
                    changed = True

                # a = 2 * name - b
                elif a not in known and name in known and b in known:
                    nx, ny = known[name]
                    bx, by = known[b]
                    known[a] = (2 * nx - bx, 2 * ny - by)
                    changed = True

                # b = 2 * name - a
                elif b not in known and name in known and a in known:
                    nx, ny = known[name]
                    ax, ay = known[a]
                    known[b] = (2 * nx - ax, 2 * ny - ay)
                    changed = True

                else:
                    remaining.append(rule)

        rules = remaining

        if not changed:
            raise RuntimeError(
                f"Не удалось вычислить координаты {target}"
            )

    return known[target]


def solve_part1(text: str) -> str:
    known, rules = parse_rules(text)

    sx, sy = resolve(known, rules, "SHOVEL")

    return f"{format_half(sx)},{format_half(sy)}"


def solve_part2(text: str) -> str:
    known, rules = parse_rules(text)

    # Собираем все имена точек.
    names = set(known)

    for rule in rules:
        if rule[0] == "offset":
            _, name, base, dx, dy = rule
            names.update((name, base))
        else:
            _, name, a, b = rule
            names.update((name, a, b))

    names = sorted(names)
    index = {name: i for i, name in enumerate(names)}
    n = len(names)

    rows = []
    bx = []
    by = []

    def add_equation(
        coefficients: dict[str, int],
        x: int,
        y: int
    ):
        row = np.zeros(n, dtype=float)

        for name, coefficient in coefficients.items():
            row[index[name]] += coefficient

        rows.append(row)
        bx.append(x)
        by.append(y)

    # Известные координаты:
    # name = (x, y)
    for name, (x, y) in known.items():
        add_equation({name: 1}, x, y)

    for rule in rules:
        if rule[0] == "offset":
            _, name, base, dx, dy = rule

            # name - base = (dx, dy)
            add_equation(
                {name: 1, base: -1},
                2 * dx,
                2 * dy
            )

        elif rule[0] == "between":
            _, name, a, b = rule

            # 2 * name - a - b = (0, 0)
            add_equation(
                {name: 2, a: -1, b: -1},
                0,
                0
            )

    A = np.array(rows, dtype=float)
    bx = np.array(bx, dtype=float)
    by = np.array(by, dtype=float)

    # Решаем систему для координаты X и координаты Y.
    solution_x, *_ = np.linalg.lstsq(A, bx, rcond=None)
    solution_y, *_ = np.linalg.lstsq(A, by, rcond=None)

    target_index = index["X"]

    x = round(solution_x[target_index] / 2)
    y = round(solution_y[target_index] / 2)

    return f"{x},{y}"


def main() -> None:
    text = sys.stdin.read()

    print("Part 1:", solve_part1(text))
    print("Part 2:", solve_part2(text))


if __name__ == "__main__":
    main()
