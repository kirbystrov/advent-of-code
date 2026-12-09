"""
Advent of Code 2026 — Day 9: Peaceful Parlor
https://adventofcode.com/2026/day/9

Часть 1: итеративно восстанавливаем однозначно выводимые клетки,
         суммируем время печати.
Часть 2: backtracking с propagation, degree/connectivity pruning
         и проверкой единственного цикла.
"""

from __future__ import annotations

import sys
from collections import deque

U, D, L, R = 1, 2, 4, 8
DIRS = [(-1, 0), (1, 0), (0, -1), (0, 1)]
DIR_BIT = [U, D, L, R]

MASK = {"|": U | D, "-": L | R, "F": D | R, "7": D | L, "L": U | R, "J": U | L}
SHAPES = list(MASK.keys())
BASE_TIME = {"|": 2, "-": 3, "F": 5, "7": 7, "L": 11, "J": 13}


# ─────────────────────────── общий каркас ───────────────────────────

def load_grid(text: str) -> tuple[list[str], int, int]:
    lines = [ln.rstrip("\r") for ln in text.splitlines()]
    lines = [ln for ln in lines if ln != ""]
    H = len(lines)
    W = max(len(ln) for ln in lines)
    return [ln.ljust(W, "#") for ln in lines], H, W


def build_possible(lines: list[str]) -> dict[tuple[int, int], set[str]]:
    possible: dict[tuple[int, int], set[str]] = {}
    for r, line in enumerate(lines):
        for c, ch in enumerate(line):
            if ch == "#":
                continue
            possible[(r, c)] = set(SHAPES) if ch == "." else {ch}
    return possible


def propagate(possible: dict[tuple[int, int], set[str]], H: int, W: int) -> bool:
    q = deque(possible.keys())
    in_q = set(q)
    while q:
        r, c = q.popleft()
        in_q.discard((r, c))
        cur = possible.get((r, c))
        if not cur:
            return False
        for d, (dr, dc) in enumerate(DIRS):
            nr, nc = r + dr, c + dc
            outside = not (0 <= nr < H and 0 <= nc < W) or (nr, nc) not in possible
            if outside:
                if any(MASK[s] & DIR_BIT[d] for s in cur):
                    new = {s for s in cur if not (MASK[s] & DIR_BIT[d])}
                    if not new:
                        return False
                    possible[(r, c)] = new
                    if (r, c) not in in_q:
                        q.append((r, c)); in_q.add((r, c))
                continue
            my_bit = DIR_BIT[d]
            ne_bit = DIR_BIT[d ^ 1]
            old = possible[(nr, nc)]
            cur_yes = any(MASK[s] & my_bit for s in cur)
            cur_no = any(not (MASK[s] & my_bit) for s in cur)
            new = set()
            for s in old:
                conn = bool(MASK[s] & ne_bit)
                if (conn and cur_yes) or (not conn and cur_no):
                    new.add(s)
            if len(new) < len(old):
                possible[(nr, nc)] = new
                if not new:
                    return False
                if (nr, nc) not in in_q:
                    q.append((nr, nc)); in_q.add((nr, nc))
    return True


# ───────────────────────────── часть 1 ─────────────────────────────

def solve_part1(possible: dict[tuple[int, int], set[str]], H: int, W: int) -> int:
    # итеративно фиксируем однозначные клетки
    changed = True
    while changed:
        changed = False
        for k, v in list(possible.items()):
            if len(v) == 1:
                continue
            # временно сужаем — если остался один вариант, фиксируем
            pass
        # propagate + фиксация однозначных
        if not propagate(possible, H, W):
            raise RuntimeError("противоречие при восстановлении")
        for k, v in list(possible.items()):
            if len(v) == 1 and possible[k] != v:
                pass
        # фиксируем однозначные и повторяем, пока размеры не перестанут уменьшаться
        sizes_before = sum(len(v) for v in possible.values())
        if not propagate(possible, H, W):
            raise RuntimeError("противоречие при восстановлении")
        sizes_after = sum(len(v) for v in possible.values())
        if sizes_after < sizes_before:
            changed = True

    total = 0
    for (r, c), v in possible.items():
        if len(v) == 1:
            ch = next(iter(v))
            total += BASE_TIME[ch] * (1 + r + 1000 * c)
    return total


# ───────────────────────────── часть 2 ─────────────────────────────

def check_degree(possible: dict[tuple[int, int], set[str]]) -> bool:
    for (r, c), v in possible.items():
        if len(v) != 1:
            continue
        ch = next(iter(v))
        m = MASK[ch]
        deg = 0
        for d, (dr, dc) in enumerate(DIRS):
            if not (m & DIR_BIT[d]):
                continue
            deg += 1
            nb = (r + dr, c + dc)
            if nb not in possible:
                return False
            if not any(MASK[s] & DIR_BIT[d ^ 1] for s in possible[nb]):
                return False
        if deg != 2:
            return False
    return True


def check_connectivity(possible: dict[tuple[int, int], set[str]]) -> bool:
    cells = list(possible.keys())
    if not cells:
        return True
    start = cells[0]
    seen = {start}
    stack = [start]
    while stack:
        r, c = stack.pop()
        cur = possible[(r, c)]
        for d, (dr, dc) in enumerate(DIRS):
            nb = (r + dr, c + dc)
            if nb not in possible or nb in seen:
                continue
            # связь возможна, если кто-то из пары может соединиться в эту сторону
            if any(MASK[s] & DIR_BIT[d] for s in cur) and \
               any(MASK[s] & DIR_BIT[d ^ 1] for s in possible[nb]):
                seen.add(nb); stack.append(nb)
    return len(seen) == len(cells)


def check_cycle(final: dict[tuple[int, int], str]) -> bool:
    adj: dict[tuple[int, int], list[tuple[int, int]]] = {k: [] for k in final}
    for (r, c), ch in final.items():
        m = MASK[ch]
        for d, (dr, dc) in enumerate(DIRS):
            if m & DIR_BIT[d]:
                nb = (r + dr, c + dc)
                if nb not in final:
                    return False
                adj[(r, c)].append(nb)
    if any(len(adj[k]) != 2 for k in final):
        return False
    start = next(iter(final))
    seen = {start}
    stack = [start]
    while stack:
        v = stack.pop()
        for u in adj[v]:
            if u not in seen:
                seen.add(u); stack.append(u)
    return len(seen) == len(final)


def solve_part2(possible: dict[tuple[int, int], set[str]], H: int, W: int) -> int:
    def backtrack(work: dict[tuple[int, int], set[str]]):
        if not propagate(work, H, W):
            return None
        if not check_degree(work):
            return None
        if not check_connectivity(work):
            return None

        best = None
        best_size = 999
        for k, v in work.items():
            if 1 < len(v) < best_size:
                best_size = len(v)
                best = k
                if best_size == 2:
                    break

        if best is None:
            final = {k: next(iter(v)) for k, v in work.items()}
            return final if check_cycle(final) else None

        for shape in sorted(work[best]):
            trial = {k: set(v) for k, v in work.items()}
            trial[best] = {shape}
            res = backtrack(trial)
            if res is not None:
                return res
        return None

    final = backtrack(possible)
    if final is None:
        raise RuntimeError("не удалось достроить цикл")
    return sum(BASE_TIME[ch] * (1 + r + 1000 * c) for (r, c), ch in final.items())


# ─────────────────────────────── main ───────────────────────────────

def main() -> None:
    sys.setrecursionlimit(1_000_000)
    lines, H, W = load_grid(sys.stdin.read())

    possible1 = build_possible(lines)
    print("Part 1:", solve_part1(possible1, H, W))

    possible2 = build_possible(lines)
    print("Part 2:", solve_part2(possible2, H, W))


if __name__ == "__main__":
    main()