"""二項係数 nCr mod p（p は素数）

前計算 O(n_max) で、各クエリ O(1)。
- comb(n, r): nCr
- perm(n, r): nPr
- homo(n, r): nHr = (n+r-1)Cr（重複組合せ）
範囲外 (r < 0 or r > n) は 0。

使用例:
    c = Combination(10**6, 998244353)
    c.comb(5, 2)  # 10
"""


class Combination:
    def __init__(self, n_max, mod=998244353):
        self.mod = mod
        fac = [1] * (n_max + 1)
        for i in range(1, n_max + 1):
            fac[i] = fac[i - 1] * i % mod
        finv = [1] * (n_max + 1)
        finv[n_max] = pow(fac[n_max], mod - 2, mod)
        for i in range(n_max, 0, -1):
            finv[i - 1] = finv[i] * i % mod
        self.fac, self.finv = fac, finv

    def comb(self, n, r):
        if r < 0 or r > n:
            return 0
        return self.fac[n] * self.finv[r] % self.mod * self.finv[n - r] % self.mod

    def perm(self, n, r):
        if r < 0 or r > n:
            return 0
        return self.fac[n] * self.finv[n - r] % self.mod

    def homo(self, n, r):
        if n == 0:
            return 1 if r == 0 else 0
        return self.comb(n + r - 1, r)
