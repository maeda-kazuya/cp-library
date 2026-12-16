"""トポロジカルソート（Kahn のアルゴリズム）

topological_sort(n, edges) -> list | None
- edges: (u, v) は u -> v の有向辺（頂点は 0..n-1）
- 閉路がある場合は None を返す
- heapq 版 (lexicographic=True) で辞書順最小の順序を返す
計算量: O(V + E)（辞書順最小版は O((V + E) log V)）

使用例:
    topological_sort(4, [(0, 1), (1, 2), (0, 3)])  # [0, 1, 3, 2] など

関連問題: ref/top_sort.md
"""
from collections import deque
from heapq import heapify, heappop, heappush


def topological_sort(n, edges, lexicographic=False):
    g = [[] for _ in range(n)]
    indeg = [0] * n
    for u, v in edges:
        g[u].append(v)
        indeg[v] += 1
    order = []
    if lexicographic:
        hq = [v for v in range(n) if indeg[v] == 0]
        heapify(hq)
        while hq:
            v = heappop(hq)
            order.append(v)
            for u in g[v]:
                indeg[u] -= 1
                if indeg[u] == 0:
                    heappush(hq, u)
    else:
        q = deque(v for v in range(n) if indeg[v] == 0)
        while q:
            v = q.popleft()
            order.append(v)
            for u in g[v]:
                indeg[u] -= 1
                if indeg[u] == 0:
                    q.append(u)
    return order if len(order) == n else None
