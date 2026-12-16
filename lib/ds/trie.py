"""Trie（接頭辞木）

文字列の集合を管理する。各操作 O(|s|)。
- insert(s)
- count(s): s と完全一致する個数
- count_prefix(p): p を接頭辞に持つ文字列の個数

使用例:
    t = Trie()
    t.insert("apple"); t.insert("app")
    t.count_prefix("app")  # 2
"""


class Trie:
    def __init__(self):
        self.children = [{}]
        self.end = [0]
        self.passed = [0]

    def insert(self, s):
        v = 0
        self.passed[0] += 1
        for c in s:
            nxt = self.children[v].get(c)
            if nxt is None:
                nxt = len(self.children)
                self.children[v][c] = nxt
                self.children.append({})
                self.end.append(0)
                self.passed.append(0)
            v = nxt
            self.passed[v] += 1
        self.end[v] += 1

    def _find(self, s):
        v = 0
        for c in s:
            v = self.children[v].get(c)
            if v is None:
                return None
        return v

    def count(self, s):
        v = self._find(s)
        return 0 if v is None else self.end[v]

    def count_prefix(self, p):
        v = self._find(p)
        return 0 if v is None else self.passed[v]
