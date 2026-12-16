"""強連結成分分解（Kosaraju, 非再帰）

scc(n, edges) -> list[list[int]]
- edges: [(u, v), ...]（有向）
- 強連結成分のリストをトポロジカル順（u -> v の辺があれば u の成分が先）で返す
計算量: O(V + E)
"""


def scc(n, edges):
    g = [[] for _ in range(n)]
    rg = [[] for _ in range(n)]
    for u, v in edges:
        g[u].append(v)
        rg[v].append(u)

    order = []
    visited = [False] * n
    for s in range(n):
        if visited[s]:
            continue
        visited[s] = True
        stack = [(s, 0)]
        while stack:
            v, i = stack.pop()
            if i < len(g[v]):
                stack.append((v, i + 1))
                u = g[v][i]
                if not visited[u]:
                    visited[u] = True
                    stack.append((u, 0))
            else:
                order.append(v)

    comp = [-1] * n
    groups = []
    for s in reversed(order):
        if comp[s] != -1:
            continue
        cid = len(groups)
        comp[s] = cid
        group = [s]
        stack = [s]
        while stack:
            v = stack.pop()
            for u in rg[v]:
                if comp[u] == -1:
                    comp[u] = cid
                    group.append(u)
                    stack.append(u)
        groups.append(group)
    return groups
