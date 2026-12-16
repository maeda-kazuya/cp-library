import math
import random


def naive_is_prime(n):
    return n >= 2 and all(n % d for d in range(2, n))


def test_sieve(load):
    m = load("lib/math/sieve.py")
    for n in range(0, 200):
        assert m.sieve(n) == [naive_is_prime(i) for i in range(n + 1)]
    assert m.primes_upto(20) == [2, 3, 5, 7, 11, 13, 17, 19]


def test_factorize(load):
    m = load("lib/math/prime_factorization.py")
    assert m.factorize(1) == []
    assert m.factorize(360) == [(2, 3), (3, 2), (5, 1)]
    for n in range(1, 2000):
        fs = m.prime_factors(n)
        assert math.prod(fs) == n and all(naive_is_prime(p) for p in fs)


def test_divisors(load):
    m = load("lib/math/divisors.py")
    table = m.num_divisors_table(500)
    for n in range(1, 501):
        expect = [d for d in range(1, n + 1) if n % d == 0]
        assert m.divisors(n) == expect
        assert table[n] == len(expect)


def test_gcd_lcm(load):
    m = load("lib/math/gcd_lcm.py")
    assert m.gcd_list([12, 18, 24]) == 6
    assert m.lcm_list([2, 3, 4]) == 12
    assert m.gcd_list([]) == 0 and m.lcm_list([]) == 1


def test_modinv(load):
    m = load("lib/math/modinv.py")
    for mod in (998244353, 10**9 + 7, 10):
        for x in (1, 3, 7, 9):
            assert x * m.modinv(x, mod) % mod == 1


def test_combination(load):
    m = load("lib/math/combination.py")
    mod = 998244353
    c = m.Combination(60, mod)
    for n in range(61):
        for r in range(-1, n + 2):
            assert c.comb(n, r) == (math.comb(n, r) % mod if 0 <= r <= n else 0)
            assert c.perm(n, r) == (math.perm(n, r) % mod if 0 <= r <= n else 0)
    assert c.homo(3, 2) == 6
    c2 = m.Combination(10, 10**9 + 7)
    assert c2.comb(10, 3) == 120
