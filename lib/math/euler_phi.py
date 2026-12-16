"""オイラーのφ関数（n 以下で n と互いに素な正整数の個数）

- euler_phi(n): O(√n)
- euler_phi_table(n): φ(0..n)  O(n log log n)

累乗の剰余は組み込みの pow(a, k, mod) を使う（k が巨大でも O(log k)）。
"""


def euler_phi(n):
    res = n
    i = 2
    while i * i <= n:
        if n % i == 0:
            while n % i == 0:
                n //= i
            res -= res // i
        i += 1
    if n > 1:
        res -= res // n
    return res


def euler_phi_table(n):
    phi = list(range(n + 1))
    for i in range(2, n + 1):
        if phi[i] == i:
            for j in range(i, n + 1, i):
                phi[j] -= phi[j] // i
    return phi
