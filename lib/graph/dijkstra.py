"""ダイクストラ法（非負重みの単一始点最短路）

dijkstra(g, s) -> (dist, prev)
- g[v] = [(to, cost), ...] の隣接リスト
- dist[v]: s から v への最短距離（到達不能は INF）
- prev[v]: 最短路木での v の親（経路復元用、始点・到達不能は -1）
計算量: O((V + E) log V)

使用例:
    g = [[(1, 2), (2, 5)], [(2, 1)], []]
    dist, prev = dijkstra(g, 0)  # dist == [0, 2, 3]
    restore_path(prev, 2)        # [0, 1, 2]

関連問題: ref/dijkstra.md
"""
from heapq import heappop, heappush

INF = float("inf")


def dijkstra(g, s):
    n = len(g)
    dist = [INF] * n
    prev = [-1] * n
    dist[s] = 0
    hq = [(0, s)]
    while hq:
        d, v = heappop(hq)
        if d > dist[v]:
            continue
        for u, c in g[v]:
            nd = d + c
            if nd < dist[u]:
                dist[u] = nd
                prev[u] = v
                heappush(hq, (nd, u))
    return dist, prev


def restore_path(prev, t):
    path = []
    while t != -1:
        path.append(t)
        t = prev[t]
    return path[::-1]
