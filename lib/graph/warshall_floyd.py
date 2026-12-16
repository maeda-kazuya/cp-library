"""ワーシャルフロイド法（全点対最短路）

warshall_floyd(n, edges) -> d
- edges: [(u, v, cost), ...]（有向。無向なら両方向を入れる）
- d[i][j]: i から j への最短距離（到達不能は INF）
- 負閉路の検出: いずれかの d[i][i] < 0
計算量: O(V^3)（Python では V <= 400 程度、PyPy 推奨）
"""

INF = float("inf")


def warshall_floyd(n, edges):
    d = [[INF] * n for _ in range(n)]
    for i in range(n):
        d[i][i] = 0
    for u, v, c in edges:
        if c < d[u][v]:
            d[u][v] = c
    for k in range(n):
        dk = d[k]
        for i in range(n):
            di = d[i]
            dik = di[k]
            if dik == INF:
                continue
            for j in range(n):
                if dik + dk[j] < di[j]:
                    di[j] = dik + dk[j]
    return d
