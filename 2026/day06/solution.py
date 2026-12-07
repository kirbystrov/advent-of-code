"""
Advent of Code 2026 — Day 6: Obscured Airfield
https://adventofcode.com/2026/day/6

Часть 1: ID светильника в центре квадратной решётки.
Часть 2: координаты светильника 2026 после ориентации по светильникам 1, 2, 3.
"""

from __future__ import annotations

import sys
from collections import defaultdict, deque


def build_graph(text: str) -> dict[int, set[int]]:
    adj: dict[int, set[int]] = defaultdict(set)
    for line in text.splitlines():
        line = line.strip()
        if not line:
            continue
        left, right = line.split("-", 1)
        u = int(left.strip())
        for part in right.split(","):
            v = int(part.strip())
            adj[u].add(v)
            adj[v].add(u)
    return adj


def bfs(adj: dict[int, set[int]], start: int) -> dict[int, int]:
    dist = {start: 0}
    q = deque([start])
    while q:
        u = q.popleft()
        for v in adj[u]:
            if v not in dist:
                dist[v] = dist[u] + 1
                q.append(v)
    return dist


def solve_part1(adj: dict[int, set[int]]) -> int:
    vertices = list(adj.keys())
    if len(vertices) == 1:
        return vertices[0]

    corners = [v for v in adj if len(adj[v]) == 2]
    A = corners[0]
    distA = bfs(adj, A)

    d = min(distA[c] for c in corners if c != A)
    B = next(c for c in corners if c != A and distA[c] == d)
    distB = bfs(adj, B)

    for v in adj:
        if distA.get(v) == d and distB.get(v) == d:
            return v
    raise RuntimeError("center not found")


def solve_part2(adj: dict[int, set[int]]) -> tuple[int, int]:
    nodes = list(adj.keys())
    corners = [v for v in nodes if len(adj[v]) == 2]
    A = corners[0]
    distA = bfs(adj, A)
    C = max(distA, key=lambda v: distA[v])
    W = distA[C] // 2 + 1

    other = [c for c in corners if c not in (A, C) and distA[c] == W - 1]
    if len(other) < 2:
        other = [c for c in corners if c not in (A, C)]
    B, D = other[0], other[1]

    distB = bfs(adj, B)
    distD = bfs(adj, D)

    coords = {}
    for v in nodes:
        x = (distA[v] - distB[v] + W - 1) // 2
        y = (distA[v] - distD[v] + W - 1) // 2
        coords[v] = (x, y)

    z1, z2, z3 = coords[1], coords[2], coords[3]
    zt = coords[2026]
    w1, w2, w3 = (47, 30), (29, 59), (56, 35)

    def solve_transform(p1, P1, p2, P2, p3, P3, reflect):
        x1, y1 = p1
        X1, Y1 = P1
        x2, y2 = p2
        X2, Y2 = P2
        x3, y3 = p3
        X3, Y3 = P3
        dx, dy = x2 - x1, y2 - y1
        dX, dY = X2 - X1, Y2 - Y1
        denom = dx * dx + dy * dy
        if denom == 0:
            return None
        if not reflect:
            a_num = dX * dx + dY * dy
            b_num = dY * dx - dX * dy
        else:
            a_num = dX * dx - dY * dy
            b_num = dX * dy + dY * dx
        if a_num % denom or b_num % denom:
            return None
        a, b = a_num // denom, b_num // denom
        if not reflect:
            tx = X1 - (a * x1 - b * y1)
            ty = Y1 - (b * x1 + a * y1)
            X3_ = a * x3 - b * y3 + tx
            Y3_ = b * x3 + a * y3 + ty
        else:
            tx = X1 - (a * x1 + b * y1)
            ty = Y1 - (b * x1 - a * y1)
            X3_ = a * x3 + b * y3 + tx
            Y3_ = b * x3 - a * y3 + ty
        return (a, b, tx, ty, reflect) if (X3_, Y3_) == (X3, Y3) else None

    tr = (
        solve_transform(z1, w1, z2, w2, z3, w3, False)
        or solve_transform(z1, w1, z2, w2, z3, w3, True)
        or solve_transform(z1, w1, z3, w3, z2, w2, False)
        or solve_transform(z1, w1, z3, w3, z2, w2, True)
    )
    if tr is None:
        raise RuntimeError("transform not found")

    a, b, tx, ty, reflect = tr
    xt, yt = zt
    if not reflect:
        X = a * xt - b * yt + tx
        Y = b * xt + a * yt + ty
    else:
        X = a * xt + b * yt + tx
        Y = b * xt - a * yt + ty
    return X, Y


def main() -> None:
    adj = build_graph(sys.stdin.read())
    print("Part 1:", solve_part1(adj))
    x, y = solve_part2(adj)
    print(f"Part 2: {x},{y}")


if __name__ == "__main__":
    main()