"""
Advent of Code 2026 — Day 10: Icy Expanse
https://adventofcode.com/2026/day/10

Part 1: minimum total individual moves to get every robot into its own shelter,
        product over all regions.
Part 2: minimum broadcast instructions (same direction for all robots),
        product over all regions.
"""

from __future__ import annotations

import heapq
import sys
from collections import deque
from itertools import permutations

INF = 10**9
DIRS = [(-1, 0), (1, 0), (0, -1), (0, 1)]


# ─────────────────────────── parsing ───────────────────────────

def parse_regions(text: str) -> list[list[str]]:
    regions: list[list[str]] = []
    cur: list[str] = []
    for line in text.splitlines():
        if line.strip() == "":
            if cur:
                regions.append(cur)
                cur = []
        else:
            cur.append(line)
    if cur:
        regions.append(cur)
    return regions


# ───────────────────────────── part 1 ─────────────────────────────

def solve_region_part1(grid: list[str]) -> int:
    H = len(grid)
    W = max(len(row) for row in grid)
    grid = [row.ljust(W, "#") for row in grid]

    robots: list[tuple[int, int]] = []
    shelters: list[tuple[int, int]] = []
    for r in range(H):
        for c in range(W):
            ch = grid[r][c]
            if ch == "@":
                robots.append((r, c))
            elif ch == "S":
                shelters.append((r, c))

    if not robots:
        return 1

    # BFS from each robot across passable tiles (not '#')
    all_dists = []
    for start in robots:
        dmap = {start: 0}
        q = deque([start])
        while q:
            r, c = q.popleft()
            for dr, dc in DIRS:
                nr, nc = r + dr, c + dc
                if 0 <= nr < H and 0 <= nc < W and (nr, nc) not in dmap:
                    if grid[nr][nc] != "#":
                        dmap[(nr, nc)] = dmap[(r, c)] + 1
                        q.append((nr, nc))
        all_dists.append(dmap)

    n = len(robots)
    m = len(shelters)
    cost = [[INF] * m for _ in range(n)]
    for i in range(n):
        for j, sh in enumerate(shelters):
            if sh in all_dists[i]:
                cost[i][j] = all_dists[i][sh]

    # exact minimum via permutations (n is small)
    if n <= 8:
        best = INF
        for perm in permutations(range(m), n):
            s = sum(cost[i][perm[i]] for i in range(n))
            if s < best:
                best = s
        return best

    # Hungarian algorithm for larger n (requires numpy)
    import numpy as np
    a = np.array(cost, dtype=np.int64)
    if n < m:
        a = np.vstack([a, np.zeros((m - n, m), dtype=np.int64)])
    elif m < n:
        a = np.hstack([a, np.zeros((n, n - m), dtype=np.int64)])
    size = a.shape[0]
    u = np.zeros(size + 1, dtype=np.int64)
    v = np.zeros(size + 1, dtype=np.int64)
    p = np.zeros(size + 1, dtype=np.int64)
    way = np.zeros(size + 1, dtype=np.int64)
    for i in range(1, size + 1):
        p[0] = i
        j0 = 0
        minv = np.full(size + 1, INF, dtype=np.int64)
        used = np.zeros(size + 1, dtype=bool)
        while True:
            used[j0] = True
            i0 = p[j0]
            delta = INF
            j1 = 0
            for j in range(1, size + 1):
                if not used[j]:
                    cur = a[i0 - 1][j - 1] - u[i0] - v[j]
                    if cur < minv[j]:
                        minv[j] = cur
                        way[j] = j0
                    if minv[j] < delta:
                        delta = minv[j]
                        j1 = j
            for j in range(size + 1):
                if used[j]:
                    u[p[j]] += delta
                    v[j] -= delta
                else:
                    minv[j] -= delta
            j0 = j1
            if p[j0] == 0:
                break
        while True:
            j1 = way[j0]
            p[j0] = p[j1]
            j0 = j1
            if j0 == 0:
                break
    result = 0
    for j in range(1, size + 1):
        if p[j] != 0 and p[j] - 1 < n and j - 1 < m:
            result += a[p[j] - 1][j - 1]
    return int(result)


# ───────────────────────────── part 2 ─────────────────────────────

def solve_region_part2(grid: list[str]) -> int:
    H = len(grid)
    W = max(map(len, grid))
    grid = [row.ljust(W, "#") for row in grid]

    cells: list[tuple[int, int]] = []
    idx: dict[tuple[int, int], int] = {}
    robots: list[int] = []
    shelters: list[int] = []

    for r in range(H):
        for c in range(W):
            ch = grid[r][c]
            if ch != "#":
                idx[(r, c)] = len(cells)
                cells.append((r, c))
                if ch == "@":
                    robots.append(len(cells) - 1)
                elif ch == "S":
                    shelters.append(len(cells) - 1)

    if len(robots) != len(shelters):
        raise ValueError("robots and shelters counts differ")

    n = len(cells)
    neighbors: list[list[int]] = []
    for r, c in cells:
        neighbors.append([idx.get((r + dr, c + dc), -1) for dr, dc in DIRS])

    # connected components
    comp = [-1] * n
    comp_count = 0
    for s in range(n):
        if comp[s] != -1:
            continue
        q = deque([s])
        comp[s] = comp_count
        while q:
            v = q.popleft()
            for u in neighbors[v]:
                if u != -1 and comp[u] == -1:
                    comp[u] = comp_count
                    q.append(u)
        comp_count += 1

    robots_by_comp: dict[int, list[int]] = {}
    shelters_by_comp: dict[int, list[int]] = {}
    for p in robots:
        robots_by_comp.setdefault(comp[p], []).append(p)
    for p in shelters:
        shelters_by_comp.setdefault(comp[p], []).append(p)

    for cc in range(comp_count):
        if len(robots_by_comp.get(cc, [])) != 1 or len(shelters_by_comp.get(cc, [])) != 1:
            raise ValueError("expected one robot and one shelter per component")

    starts = tuple(robots)
    goals = tuple(shelters_by_comp[comp[p]][0] for p in robots)

    # distance map from each goal back to every reachable cell
    dist_to_goal = []
    for goal in goals:
        dist = {goal: 0}
        q = deque([goal])
        while q:
            v = q.popleft()
            for u in neighbors[v]:
                if u != -1 and u not in dist:
                    dist[u] = dist[v] + 1
                    q.append(u)
        dist_to_goal.append(dist)

    def heuristic(state: tuple[int, ...]) -> int:
        return max(dist_to_goal[i][pos] for i, pos in enumerate(state))

    start_h = heuristic(starts)
    pq: list[tuple[int, int, tuple[int, ...]]] = [(start_h, 0, starts)]
    best = {starts: 0}

    while pq:
        _f, steps, state = heapq.heappop(pq)
        if best.get(state) != steps:
            continue
        if state == goals:
            return steps
        for direction in range(4):
            new_state = tuple(
                neighbors[pos][direction] if neighbors[pos][direction] != -1 else pos
                for pos in state
            )
            if new_state == state:
                continue
            ns = steps + 1
            if ns < best.get(new_state, INF):
                best[new_state] = ns
                heapq.heappush(pq, (ns + heuristic(new_state), ns, new_state))

    raise ValueError("no solution")


# ─────────────────────────────── main ───────────────────────────────

def main() -> None:
    regions = parse_regions(sys.stdin.read())
    total1 = 1
    total2 = 1
    for reg in regions:
        total1 *= solve_region_part1(reg)
        total2 *= solve_region_part2(reg)
    print("Part 1:", total1)
    print("Part 2:", total2)


if __name__ == "__main__":
    main()