"""
Advent of Code 2026 — Day 5: Rhythmic Factory
https://adventofcode.com/2026/day/5

Часть 1: сумма чисел, достижимых не более чем за 3 нажатия.
Часть 2: сумма всех чисел, достижимых за любое число нажатий,
         с ограничением «на экране не более 4 цифр» (0…9999).
"""

from __future__ import annotations

import re
import sys

LIMIT = 10_000  # максимум 4 цифры: 0..9999


def parse_buttons(text: str) -> list[str]:
    """Из строки вида '[3] [*11] [oct]' вытаскивает список кнопок."""
    return re.findall(r"\[([^\]]+)\]", text)


def apply(x: int, btn: str, limit: int | None = None) -> int:
    """Результат нажатия btn на значение x.

    Если задан limit и результат >= limit — кнопка «не срабатывает»,
    возвращается исходное x (безопасность микроволновки).
    """
    if btn == "oct":
        y = int(format(x, "o"))
    elif btn == "bksp":
        s = str(x)
        y = int(s[:-1]) if len(s) > 1 else 0
    elif btn.startswith("*"):
        y = x * int(btn[1:])
    elif btn.startswith("/"):
        y = x // int(btn[1:])
    elif "->" in btn:
        a, b = btn.split("->", 1)
        y = int(str(x).replace(a, b))
    else:  # [A] — дописать A
        y = int(btn) if x == 0 else int(str(x) + btn)

    if limit is not None and y >= limit:
        return x
    return y


def solve_part1(buttons: list[str]) -> int:
    reachable: set[int] = {0}
    for _ in range(3):
        nxt: set[int] = set()
        for x in reachable:
            for b in buttons:
                nxt.add(apply(x, b))
        reachable |= nxt
    return sum(reachable)


def solve_part2(buttons: list[str]) -> int:
    reachable: set[int] = {0}
    stack: list[int] = [0]
    while stack:
        x = stack.pop()
        for b in buttons:
            y = apply(x, b, LIMIT)
            if y not in reachable:
                reachable.add(y)
                stack.append(y)
    return sum(reachable)


def main() -> None:
    text = sys.stdin.read()
    buttons = parse_buttons(text)
    print("Part 1:", solve_part1(buttons))
    print("Part 2:", solve_part2(buttons))


if __name__ == "__main__":
    main()