"""オイラーツアー（部分木を区間に変換）

euler_tour(g, root=0) -> (tin, tout, order)
- order: DFS の行きがけ順
- 頂点 v の部分木は order[tin[v]:tout[v]] に対応する
  → 部分木への操作を BIT / セグメント木の区間操作に帰着できる
非再帰、O(n)
"""


def euler_tour(g, root=0):
    n = len(g)
    tin = [0] * n
    tout = [0] * n
    order = []
    visited = [False] * n
    visited[root] = True
    stack = [(root, 0)]
    tin[root] = 0
    order.append(root)
    while stack:
        v, i = stack.pop()
        if i < len(g[v]):
            stack.append((v, i + 1))
            u = g[v][i]
            if not visited[u]:
                visited[u] = True
                tin[u] = len(order)
                order.append(u)
                stack.append((u, 0))
        else:
            tout[v] = len(order)
    return tin, tout, order
