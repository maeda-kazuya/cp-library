"""Union-Find（任意のハッシュ可能なキー版）

頂点数が事前に分からない・頂点が文字列や大きな整数のときに使う。
union by size + 経路圧縮（非再帰）。

使用例:
    uf = UnionFindDict()
    uf.union("a", "b"); uf.same("a", "b")  # True
"""


class UnionFindDict:
    def __init__(self):
        self.parent = {}
        self.sz = {}

    def find(self, x):
        if x not in self.parent:
            self.parent[x] = x
            self.sz[x] = 1
            return x
        root = x
        while self.parent[root] != root:
            root = self.parent[root]
        while self.parent[x] != root:
            self.parent[x], x = root, self.parent[x]
        return root

    def union(self, x, y):
        x, y = self.find(x), self.find(y)
        if x == y:
            return False
        if self.sz[x] < self.sz[y]:
            x, y = y, x
        self.parent[y] = x
        self.sz[x] += self.sz[y]
        return True

    def same(self, x, y):
        return self.find(x) == self.find(y)

    def size(self, x):
        return self.sz[self.find(x)]
