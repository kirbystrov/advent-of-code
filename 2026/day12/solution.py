"""
Advent of Code 2026 — Day 12: Unfathomable Workshop
https://adventofcode.com/2026/day/12

Part 1: shortest path from the leftmost column to the rightmost column
        after 8 recursive expansions and a mundane deployment.
Part 2: a gift — no additional puzzle or code (the second star is awarded
        automatically for solving Part 1).
"""

from __future__ import annotations

import heapq
import os
import re
import sys
from collections import deque

INF = float("inf")
STEP = [(0, -1), (1, 0), (0, 1), (-1, 0)]
OPP = [2, 3, 0, 1]


# ─────────────────────────── parsing ───────────────────────────

def parse(text: str) -> dict[str, tuple[list[str], list[str]]]:
    lines = text.split("\n")
    rooms: dict[str, tuple[list[str], list[str]]] = {}
    i = 0
    while i < len(lines):
        m = re.match(r'Room "(.)":', lines[i].strip())
        if not m:
            i += 1
            continue
        j = i + 1
        while j < len(lines) and not lines[j].strip():
            j += 1
        n = len(lines[j].strip())
        names = [lines[j + k].strip() for k in range(n)]
        j += n
        while j < len(lines) and not lines[j].strip():
            j += 1
        mund = [lines[j + k].strip() for k in range(n)]
        rooms[m.group(1)] = (names, mund)
        i = j + n
    return rooms


# ───────────────────────────── part 1 ─────────────────────────────

def solve_part1(text: str, expansions: int = 8) -> int:
    rooms = parse(text)
    N = len(next(iter(rooms.values()))[0])
    c = N // 2
    PORTS = [(0, c), (c, N - 1), (N - 1, c), (c, 0)]
    OUTER = [(0, c, 0), (c, N - 1, 1), (N - 1, c, 2), (c, 0, 3)]
    names = {k: v[0] for k, v in rooms.items()}

    def bfs(g, srcs):
        d = {s: 0 for s in srcs}
        q = deque(srcs)
        while q:
            r, cc = q.popleft()
            for dr, dc in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                nr, nc = r + dr, cc + dc
                if 0 <= nr < N and 0 <= nc < N and g[nr][nc] == "." and (nr, nc) not in d:
                    d[(nr, nc)] = d[(r, cc)] + 1
                    q.append((nr, nc))
        return d

    M, S, E = {}, {}, {}
    for k, (_, g) in rooms.items():
        dp = [bfs(g, [PORTS[p]]) if g[PORTS[p][0]][PORTS[p][1]] == "." else {} for p in range(4)]
        M[k] = [[dp[p].get(PORTS[q], INF) for q in range(4)] for p in range(4)]
        left = bfs(g, [(r, 0) for r in range(N) if g[r][0] == "."])
        right = bfs(g, [(r, N - 1) for r in range(N) if g[r][N - 1] == "."])
        S[k] = [left.get(PORTS[p], INF) for p in range(4)]
        E[k] = [right.get(PORTS[p], INF) for p in range(4)]

    def dij(t, inits):
        grid = names[t]
        dist = dict(inits)
        h = [(d, s) for s, d in inits.items()]
        heapq.heapify(h)
        while h:
            d, s = heapq.heappop(h)
            if d > dist[s]:
                continue
            r, cc, p = s
            row = M[grid[r][cc]][p]
            for q in range(4):
                nd = d + row[q]
                if nd < dist.get((r, cc, q), INF):
                    dist[(r, cc, q)] = nd
                    heapq.heappush(h, (nd, (r, cc, q)))
            dx, dy = STEP[p]
            nr, nc = r + dy, cc + dx
            if 0 <= nr < N and 0 <= nc < N:
                k = (nr, nc, OPP[p])
                if d + 1 < dist.get(k, INF):
                    dist[k] = d + 1
                    heapq.heappush(h, (d + 1, k))
        return dist

    def starts(t):
        inits = {}
        for r in range(N):
            for q in range(4):
                v = S[names[t][r][0]][q]
                if v < INF:
                    inits[(r, 0, q)] = v
        return inits

    for _ in range(expansions):
        M2, S2, E2 = {}, {}, {}
        for t in names:
            M2[t] = [[INF] * 4 for _ in range(4)]
            E2[t] = [INF] * 4
            for p in range(4):
                d = dij(t, {OUTER[p]: 0})
                for q in range(4):
                    M2[t][p][q] = d.get(OUTER[q], INF)
                E2[t][p] = min(d.get((r, N - 1, q), INF) + E[names[t][r][N - 1]][q]
                               for r in range(N) for q in range(4))
            d = dij(t, starts(t))
            S2[t] = [d.get(OUTER[q], INF) for q in range(4)]
        M, S, E = M2, S2, E2

    d = dij("T", starts("T"))
    return min(d.get((r, N - 1, q), INF) + E[names["T"][r][N - 1]][q]
               for r in range(N) for q in range(4))


# ─────────────────────────────── main ───────────────────────────────

def main() -> None:
    here = os.path.dirname(os.path.abspath(__file__))
    with open(os.path.join(here, "input.txt"), encoding="utf-8") as f:
        text = f.read()
    print("Part 1:", solve_part1(text, 8))


if __name__ == "__main__":
    main()