"""拡張ユークリッドの互除法・中国剰余定理

- ext_gcd(a, b) -> (g, x, y): a*x + b*y = g = gcd(a, b)
- crt(rs, ms) -> (r, m): x ≡ rs[i] (mod ms[i]) を全て満たす x ≡ r (mod m)
  解なしなら (0, 0)。法は互いに素でなくてよい。

使用例:
    crt([2, 3, 2], [3, 5, 7])  # (23, 105)
"""


def ext_gcd(a, b):
    x0, y0, x1, y1 = 1, 0, 0, 1
    while b:
        q = a // b
        a, b = b, a - q * b
        x0, x1 = x1, x0 - q * x1
        y0, y1 = y1, y0 - q * y1
    return a, x0, y0


def crt(rs, ms):
    r, m = 0, 1
    for ri, mi in zip(rs, ms):
        g, p, _ = ext_gcd(m, mi)
        if (ri - r) % g:
            return 0, 0
        t = (ri - r) // g * p % (mi // g)
        r += m * t
        m = m // g * mi
        r %= m
    return r, m
