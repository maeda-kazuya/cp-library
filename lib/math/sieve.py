"""エラトステネスの篩

- sieve(n): is_prime[0..n] を返す。O(n log log n)
- primes_upto(n): n 以下の素数のリスト

使用例:
    primes_upto(20)  # [2, 3, 5, 7, 11, 13, 17, 19]
"""


def sieve(n):
    is_prime = [True] * (n + 1)
    is_prime[0] = False
    if n >= 1:
        is_prime[1] = False
    i = 2
    while i * i <= n:
        if is_prime[i]:
            is_prime[i * i :: i] = [False] * len(range(i * i, n + 1, i))
        i += 1
    return is_prime


def primes_upto(n):
    return [i for i, p in enumerate(sieve(n)) if p]
