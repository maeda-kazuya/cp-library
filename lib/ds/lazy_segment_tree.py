"""遅延評価セグメント木（区間作用・区間取得）

LazySegmentTree(a, op, e, mapping, composition, id_)
- op(x, y): 値の二項演算, e: その単位元
- mapping(f, x): 作用 f を値 x に適用
- composition(f, g): f ∘ g（先に g、後に f を適用する作用）
- id_: 恒等作用
- apply(l, r, f): a[l..r-1] に f を作用      O(log n)
- prod(l, r): op(a[l], ..., a[r-1])          O(log n)
- set(i, x) / get(i)

例: 区間加算・区間最小
    INF = float("inf")
    st = LazySegmentTree([0] * n, min, INF,
                         lambda f, x: x + f, lambda f, g: f + g, 0)
例: 区間加算・区間和（値を (和, 長さ) で持つ）
    st = LazySegmentTree([(v, 1) for v in a],
                         lambda x, y: (x[0] + y[0], x[1] + y[1]), (0, 0),
                         lambda f, x: (x[0] + f * x[1], x[1]),
                         lambda f, g: f + g, 0)
"""


class LazySegmentTree:
    def __init__(self, a, op, e, mapping, composition, id_):
        self.op, self.e = op, e
        self.mapping, self.composition, self.id = mapping, composition, id_
        self.n = len(a)
        self.log = max(1, (self.n - 1).bit_length())
        self.size = 1 << self.log
        self.d = [e] * (2 * self.size)
        self.lz = [id_] * self.size
        self.d[self.size : self.size + self.n] = a
        for i in range(self.size - 1, 0, -1):
            self._update(i)

    def _update(self, k):
        self.d[k] = self.op(self.d[2 * k], self.d[2 * k + 1])

    def _all_apply(self, k, f):
        self.d[k] = self.mapping(f, self.d[k])
        if k < self.size:
            self.lz[k] = self.composition(f, self.lz[k])

    def _push(self, k):
        if self.lz[k] != self.id:
            self._all_apply(2 * k, self.lz[k])
            self._all_apply(2 * k + 1, self.lz[k])
            self.lz[k] = self.id

    def set(self, p, x):
        p += self.size
        for i in range(self.log, 0, -1):
            self._push(p >> i)
        self.d[p] = x
        for i in range(1, self.log + 1):
            self._update(p >> i)

    def get(self, p):
        p += self.size
        for i in range(self.log, 0, -1):
            self._push(p >> i)
        return self.d[p]

    def prod(self, l, r):
        if l == r:
            return self.e
        l += self.size
        r += self.size
        for i in range(self.log, 0, -1):
            if ((l >> i) << i) != l:
                self._push(l >> i)
            if ((r >> i) << i) != r:
                self._push((r - 1) >> i)
        sml, smr = self.e, self.e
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

    def apply(self, l, r, f):
        if l == r:
            return
        l += self.size
        r += self.size
        for i in range(self.log, 0, -1):
            if ((l >> i) << i) != l:
                self._push(l >> i)
            if ((r >> i) << i) != r:
                self._push((r - 1) >> i)
        l2, r2 = l, r
        while l < r:
            if l & 1:
                self._all_apply(l, f)
                l += 1
            if r & 1:
                r -= 1
                self._all_apply(r, f)
            l >>= 1
            r >>= 1
        l, r = l2, r2
        for i in range(1, self.log + 1):
            if ((l >> i) << i) != l:
                self._update(l >> i)
            if ((r >> i) << i) != r:
                self._update((r - 1) >> i)
