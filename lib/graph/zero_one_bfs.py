"""0-1 BFS（辺の重みが 0 か 1 の最短路）

g[v] = [(to, cost), ...]（cost は 0 または 1）。到達不能は -1。O(V + E)

使用例:
    zero_one_bfs([[(1, 0), (2, 1)], [(2, 0)], []], 0)  # [0, 0, 0]
"""
from collections import deque


def zero_one_bfs(g, s):
    n = len(g)
    INF = float("inf")
    dist = [INF] * n
    dist[s] = 0
    q = deque([s])
    while q:
        v = q.popleft()
        d = dist[v]
        for u, c in g[v]:
            if d + c < dist[u]:
                dist[u] = d + c
                if c == 0:
                    q.appendleft(u)
                else:
                    q.append(u)
    return [d if d != INF else -1 for d in dist]
