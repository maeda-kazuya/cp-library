"""二部グラフ判定（2 彩色）

is_bipartite(g) -> color | None
- g: 無向グラフの隣接リスト
- 二部グラフなら各頂点の色 (0 / 1) のリスト、そうでなければ None
計算量: O(V + E)

関連問題: ref/bipartite_graph.md
"""


def is_bipartite(g):
    n = len(g)
    color = [-1] * n
    for s in range(n):
        if color[s] != -1:
            continue
        color[s] = 0
        stack = [s]
        while stack:
            v = stack.pop()
            for u in g[v]:
                if color[u] == -1:
                    color[u] = color[v] ^ 1
                    stack.append(u)
                elif color[u] == color[v]:
                    return None
    return color
