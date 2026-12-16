"""最小全域木（クラスカル法）

kruskal(n, edges) -> (total_cost, used_edges)
- edges: [(cost, u, v), ...]（無向）
- グラフが非連結なら最小全域森を返す（len(used_edges) < n - 1 で判定）
計算量: O(E log E)
"""


def kruskal(n, edges):
    parent = list(range(n))

    def find(x):
        while parent[x] != x:
            parent[x] = parent[parent[x]]
            x = parent[x]
        return x

    total = 0
    used = []
    for c, u, v in sorted(edges):
        ru, rv = find(u), find(v)
        if ru != rv:
            parent[ru] = rv
            total += c
            used.append((c, u, v))
    return total, used
