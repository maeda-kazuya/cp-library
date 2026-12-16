"""最小素因数篩 (Smallest Prime Factor)

n 以下の多数の数を素因数分解するときに使う。
前計算 O(n log log n)、各分解 O(log x)

使用例:
    spf = build_spf(10**6)
    factorize_spf(360, spf)  # [(2, 3), (3, 2), (5, 1)]
"""


def build_spf(n):
    spf = list(range(n + 1))
    i = 2
    while i * i <= n:
        if spf[i] == i:
            for j in range(i * i, n + 1, i):
                if spf[j] == j:
                    spf[j] = i
        i += 1
    return spf


def factorize_spf(x, spf):
    res = []
    while x > 1:
        p = spf[x]
        e = 0
        while x % p == 0:
            x //= p
            e += 1
        res.append((p, e))
    return res
