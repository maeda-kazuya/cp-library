"""最小共通祖先 LCA（ダブリング）

LCA(g, root=0)
- g: 木の隣接リスト（無向）
- lca(u, v): 最小共通祖先          O(log n)
- dist(u, v): u と v の距離（辺数）
- depth[v]: 根からの深さ
前計算 O(n log n)、非再帰
"""


class LCA:
    def __init__(self, g, root=0):
        n = len(g)
        self.log = max(1, n.bit_length())
        parent = [-1] * n
        depth = [0] * n
        order = [root]
        parent[root] = root
        for v in order:
            for u in g[v]:
                if parent[u] == -1:
                    parent[u] = v
                    depth[u] = depth[v] + 1
                    order.append(u)
        self.depth = depth
        self.up = [parent]
        for _ in range(self.log - 1):
            prev = self.up[-1]
            self.up.append([prev[prev[v]] for v in range(n)])

    def lca(self, u, v):
        if self.depth[u] < self.depth[v]:
            u, v = v, u
        diff = self.depth[u] - self.depth[v]
        k = 0
        while diff:
            if diff & 1:
                u = self.up[k][u]
            diff >>= 1
            k += 1
        if u == v:
            return u
        for k in range(self.log - 1, -1, -1):
            if self.up[k][u] != self.up[k][v]:
                u = self.up[k][u]
                v = self.up[k][v]
        return self.up[0][u]

    def dist(self, u, v):
        return self.depth[u] + self.depth[v] - 2 * self.depth[self.lca(u, v)]
