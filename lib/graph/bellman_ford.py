"""ベルマンフォード法（負の辺を含む単一始点最短路）

bellman_ford(n, edges, s) -> dist | None
- edges: [(u, v, cost), ...]
- s から到達可能な負閉路があれば None
- 到達不能は INF
計算量: O(VE)

ある頂点 t までの距離が負閉路の影響で -∞ になるかを知りたい場合は
bellman_ford_neg_inf を使う（-∞ になる頂点は -INF）。
"""

INF = float("inf")


def bellman_ford(n, edges, s):
    dist = [INF] * n
    dist[s] = 0
    for i in range(n):
        updated = False
        for u, v, c in edges:
            if dist[u] != INF and dist[u] + c < dist[v]:
                dist[v] = dist[u] + c
                updated = True
        if not updated:
            return dist
        if i == n - 1:
            return None
    return dist


def bellman_ford_neg_inf(n, edges, s):
    dist = [INF] * n
    dist[s] = 0
    for i in range(2 * n):
        for u, v, c in edges:
            if dist[u] == INF:
                continue
            if dist[u] == -INF or dist[u] + c < dist[v]:
                dist[v] = dist[u] + c if i < n - 1 else -INF
    return dist
