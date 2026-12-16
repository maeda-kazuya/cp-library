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


def test_spf(load):
    m = load("lib/math/spf.py")
    pf = load("lib/math/prime_factorization.py")
    spf = m.build_spf(3000)
    for x in range(1, 3001):
        assert m.factorize_spf(x, spf) == pf.factorize(x)


def test_ext_gcd_crt(load):
    m = load("lib/math/ext_gcd.py")
    rng = random.Random(0)
    for _ in range(500):
        a, b = rng.randint(0, 100), rng.randint(0, 100)
        g, x, y = m.ext_gcd(a, b)
        assert g == math.gcd(a, b) and a * x + b * y == g
    assert m.crt([2, 3, 2], [3, 5, 7]) == (23, 105)
    for _ in range(300):
        ms = [rng.randint(1, 12) for _ in range(rng.randint(1, 3))]
        rs = [rng.randrange(mi) for mi in ms]
        L = math.lcm(*ms)
        sols = [x for x in range(L) if all(x % mi == ri for ri, mi in zip(rs, ms))]
        assert m.crt(rs, ms) == ((sols[0], L) if sols else (0, 0))


def test_matrix(load):
    m = load("lib/math/matrix.py")
    fib = [0, 1]
    for _ in range(100):
        fib.append(fib[-1] + fib[-2])
    for n in range(100):
        assert m.mat_pow([[1, 1], [1, 0]], n, 10**9 + 7)[0][1] == fib[n] % (10**9 + 7)


def test_euler_phi(load):
    m = load("lib/math/euler_phi.py")
    table = m.euler_phi_table(300)
    for n in range(1, 301):
        expect = sum(math.gcd(n, k) == 1 for k in range(1, n + 1))
        assert m.euler_phi(n) == table[n] == expect
