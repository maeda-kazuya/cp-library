"""木の直径

tree_diameter(g) -> (length, path)
- g[v] = [(to, cost), ...]（無向の重み付き木。重みなしなら cost=1）
- 2 回の DFS（非再帰）で求める。O(n)
"""


def _farthest(g, s):
    n = len(g)
    dist = [-1] * n
    parent = [-1] * n
    dist[s] = 0
    stack = [s]
    while stack:
        v = stack.pop()
        for u, c in g[v]:
            if dist[u] == -1:
                dist[u] = dist[v] + c
                parent[u] = v
                stack.append(u)
    t = max(range(n), key=lambda v: dist[v])
    return t, dist, parent


def tree_diameter(g):
    a, _, _ = _farthest(g, 0)
    b, dist, parent = _farthest(g, a)
    path = [b]
    while path[-1] != a:
        path.append(parent[path[-1]])
    return dist[b], path
