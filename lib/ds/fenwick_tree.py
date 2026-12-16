"""Fenwick Tree (Binary Indexed Tree)

長さ n の配列（0-indexed）に対して
- add(i, x): a[i] += x            O(log n)
- sum(r): a[0] + ... + a[r-1]     O(log n)
- range_sum(l, r): a[l] + ... + a[r-1]
- lower_bound(w): sum(i+1) >= w となる最小の i（a が全て非負のとき）。なければ n

転倒数の例:
    ft = FenwickTree(n)
    inv = 0
    for i, x in enumerate(a):  # a は 0..n-1 の順列
        inv += i - ft.sum(x + 1)
        ft.add(x, 1)
"""


class FenwickTree:
    def __init__(self, n):
        self.n = n
        self.tree = [0] * (n + 1)

    def add(self, i, x):
        i += 1
        while i <= self.n:
            self.tree[i] += x
            i += i & -i

    def sum(self, r):
        s = 0
        while r > 0:
            s += self.tree[r]
            r -= r & -r
        return s

    def range_sum(self, l, r):
        return self.sum(r) - self.sum(l)

    def lower_bound(self, w):
        if w <= 0:
            return 0
        pos = 0
        k = 1 << self.n.bit_length()
        while k:
            if pos + k <= self.n and self.tree[pos + k] < w:
                pos += k
                w -= self.tree[pos]
            k >>= 1
        return pos
