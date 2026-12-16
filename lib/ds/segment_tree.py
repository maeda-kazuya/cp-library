"""セグメント木（非再帰、モノイドを引数で渡す）

SegmentTree(a, op, e)
- a: 初期配列, op: 二項演算（結合則を満たす）, e: 単位元
- set(i, x) / get(i): 1 点更新・取得          O(log n)
- prod(l, r): op(a[l], ..., a[r-1])            O(log n)
- all_prod()
- max_right(l, f): f(prod(l, r)) が True となる最大の r（f(e) は True であること）
- min_left(r, f): f(prod(l, r)) が True となる最小の l

使用例:
    st = SegmentTree([5, 3, 7], min, float("inf"))  # 区間最小
    st.prod(0, 2)  # 3
    st = SegmentTree([1, 2, 3], lambda x, y: x + y, 0)  # 区間和
"""


class SegmentTree:
    def __init__(self, a, op, e):
        self.op, self.e = op, e
        self.n = len(a)
        self.size = 1
        while self.size < self.n:
            self.size *= 2
        self.d = [e] * (2 * self.size)
        self.d[self.size : self.size + self.n] = a
        for i in range(self.size - 1, 0, -1):
            self.d[i] = op(self.d[2 * i], self.d[2 * i + 1])

    def set(self, i, x):
        i += self.size
        self.d[i] = x
        i >>= 1
        while i:
            self.d[i] = self.op(self.d[2 * i], self.d[2 * i + 1])
            i >>= 1

    def get(self, i):
        return self.d[i + self.size]

    def prod(self, l, r):
        sml, smr = self.e, self.e
        l += self.size
        r += self.size
        while l < r:
            if l & 1:
                sml = self.op(sml, self.d[l])
                l += 1
            if r & 1:
                r -= 1
                smr = self.op(self.d[r], smr)
            l >>= 1
            r >>= 1
        return self.op(sml, smr)

    def all_prod(self):
        return self.d[1]

    def max_right(self, l, f):
        if l == self.n:
            return self.n
        l += self.size
        sm = self.e
        while True:
            while l % 2 == 0:
                l >>= 1
            if not f(self.op(sm, self.d[l])):
                while l < self.size:
                    l *= 2
                    if f(self.op(sm, self.d[l])):
                        sm = self.op(sm, self.d[l])
                        l += 1
                return l - self.size
            sm = self.op(sm, self.d[l])
            l += 1
            if l & -l == l:
                return self.n

    def min_left(self, r, f):
        if r == 0:
            return 0
        r += self.size
        sm = self.e
        while True:
            r -= 1
            while r > 1 and r % 2:
                r >>= 1
            if not f(self.op(self.d[r], sm)):
                while r < self.size:
                    r = 2 * r + 1
                    if f(self.op(self.d[r], sm)):
                        sm = self.op(self.d[r], sm)
                        r -= 1
                return r + 1 - self.size
            sm = self.op(self.d[r], sm)
            if r & -r == r:
                return 0
