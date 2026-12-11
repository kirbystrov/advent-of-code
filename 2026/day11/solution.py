"""
Advent of Code 2026 — Day 11: Sprawling Warehouse
https://adventofcode.com/2026/day/11

Part 1: simulate the accumulator program starting from 2026.
Part 2: count all location IDs that end with acc == 2026,
        by working backwards through the program as interval arithmetic.
"""

from __future__ import annotations

import re
import sys

START = 2026


# ─────────────────────────── parsing ───────────────────────────

def parse_line(line: str) -> tuple[str, int, tuple[str, int] | None]:
    """Returns (op, k, cond) where op is '+' or '-', cond is ('<'|'>', Y) or None."""
    cond = None
    if " if " in line:
        instr, cond_str = line.split(" if ", 1)
        m = re.fullmatch(r"acc\s*([<>])\s*(-?\d+)", cond_str.strip())
        if not m:
            raise ValueError(f"bad condition: {line!r}")
        cond = (m.group(1), int(m.group(2)))
    else:
        instr = line

    m = re.fullmatch(r"acc\s*=\s*acc\s*\+\s*(-?\d+)", instr.strip())
    if m:
        return "+", int(m.group(1)), cond

    m = re.fullmatch(r"acc\s*=\s*(-?\d+)\s*-\s*acc", instr.strip())
    if m:
        return "-", int(m.group(1)), cond

    raise ValueError(f"bad instruction: {line!r}")


def parse_program(text: str):
    return [parse_line(l.strip()) for l in text.splitlines() if l.strip()]


# ───────────────────────────── part 1 ─────────────────────────────

def solve_part1(program) -> int:
    acc = START
    for op, k, cond in program:
        if cond is not None:
            cmp, y = cond
            if cmp == "<" and not (acc < y):
                continue
            if cmp == ">" and not (acc > y):
                continue
        if op == "+":
            acc = acc + k
        else:
            acc = k - acc
    return acc


# ───────────────────────────── part 2 ─────────────────────────────

def merge(intervals: list[tuple[int, int]]) -> list[tuple[int, int]]:
    if not intervals:
        return []
    intervals = sorted(intervals)
    out = [list(intervals[0])]
    for a, b in intervals[1:]:
        if a <= out[-1][1] + 1:
            out[-1][1] = max(out[-1][1], b)
        else:
            out.append([a, b])
    return [(a, b) for a, b in out]


def clip(intervals, lo=None, hi=None):
    res = []
    for a, b in intervals:
        left = a if lo is None else max(a, lo)
        right = b if hi is None else min(b, hi)
        if left <= right:
            res.append((left, right))
    return res


def reverse_step(intervals, op, k, cond):
    result = []

    # region where the condition is FALSE — accumulator unchanged
    if cond is not None:
        cmp, y = cond
        if cmp == "<":
            result.extend(clip(intervals, lo=y))   # acc >= y
        else:
            result.extend(clip(intervals, hi=y))   # acc <= y

    # region where the condition is TRUE — transform
    if cond is None:
        active_lo = active_hi = None
    else:
        cmp, y = cond
        if cmp == "<":
            active_lo, active_hi = None, y - 1
        else:
            active_lo, active_hi = y + 1, None

    transformed = []
    for a, b in intervals:
        if op == "+":
            transformed.append((a - k, b - k))
        else:
            transformed.append((k - b, k - a))

    result.extend(clip(transformed, active_lo, active_hi))
    return merge(result)


def solve_part2(program) -> int:
    intervals: list[tuple[int, int]] = [(START, START)]
    for op, k, cond in reversed(program):
        intervals = reverse_step(intervals, op, k, cond)
    return sum(b - a + 1 for a, b in intervals)


# ─────────────────────────────── main ───────────────────────────────

def main() -> None:
    program = parse_program(sys.stdin.read())
    print("Part 1:", solve_part1(program))
    print("Part 2:", solve_part2(program))


if __name__ == "__main__":
    main()