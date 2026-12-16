"""Union-Find（素集合データ構造）

頂点 0..n-1。union by size + 経路圧縮（非再帰）。
各操作 ほぼ O(α(n))

- find(x): 根
- union(x, y): 併合。新たに併合したら True
- same(x, y), size(x), groups()

使用例:
    uf = UnionFind(5)
    uf.union(0, 1); uf.same(0, 1)  # True

関連問題: examples/atcoder/atc001_b_union_find.py
"""


class UnionFind:
    def __init__(self, n):
        self.parent = [-1] * n  # 根なら -(集合のサイズ)

    def find(self, x):
        root = x
        while self.parent[root] >= 0:
            root = self.parent[root]
        while self.parent[x] >= 0:
            self.parent[x], x = root, self.parent[x]
        return root

    def union(self, x, y):
        x, y = self.find(x), self.find(y)
        if x == y:
            return False
        if self.parent[x] > self.parent[y]:
            x, y = y, x
        self.parent[x] += self.parent[y]
        self.parent[y] = x
        return True

    def same(self, x, y):
        return self.find(x) == self.find(y)

    def size(self, x):
        return -self.parent[self.find(x)]

    def groups(self):
        res = {}
        for v in range(len(self.parent)):
            res.setdefault(self.find(v), []).append(v)
        return list(res.values())
