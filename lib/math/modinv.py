"""mod 逆元

a / b (mod p) は a * modinv(b, p) % p で求める。
- mod が素数: フェルマーの小定理 pow(x, p - 2, p)
- Python 3.8+ では mod が素数でなくても gcd(x, mod) == 1 なら pow(x, -1, mod) で求まる

関連問題: ref/mod_inverse.md
"""


def modinv(x, mod):
    return pow(x, -1, mod)
