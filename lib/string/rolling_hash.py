"""ローリングハッシュ（mod 2^61 - 1、基数はランダム）

RollingHash(s)
- get(l, r): s[l:r] のハッシュ値  O(1)
- 別の文字列と比較する場合は同じ base を使う: RollingHash(t, base=rh.base)
前計算 O(n)
"""
import random

RH_MOD = (1 << 61) - 1


class RollingHash:
    def __init__(self, s, base=None):
        self.base = base or random.randrange(10**5, RH_MOD - 1)
        n = len(s)
        self.h = [0] * (n + 1)
        self.pw = [1] * (n + 1)
        for i, c in enumerate(s):
            v = ord(c) if isinstance(c, str) else c
            self.h[i + 1] = (self.h[i] * self.base + v) % RH_MOD
            self.pw[i + 1] = self.pw[i] * self.base % RH_MOD

    def get(self, l, r):
        return (self.h[r] - self.h[l] * self.pw[r - l]) % RH_MOD
