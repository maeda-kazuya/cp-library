"""素因数分解（試し割り）

- factorize(n): [(素因数, 指数), ...] を昇順で返す。O(√n)
- prime_factors(n): 重複を含む素因数のリスト（例: 12 -> [2, 2, 3]）

多数の数を分解する場合は lib/math/spf.py（最小素因数篩）を使う。

使用例:
    factorize(360)  # [(2, 3), (3, 2), (5, 1)]
"""


def factorize(n):
    res = []
    i = 2
    while i * i <= n:
        if n % i == 0:
            e = 0
            while n % i == 0:
                n //= i
                e += 1
            res.append((i, e))
        i += 1
    if n > 1:
        res.append((n, 1))
    return res


def prime_factors(n):
    return [p for p, e in factorize(n) for _ in range(e)]
