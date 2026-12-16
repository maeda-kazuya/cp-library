import random


def rand_str(rng, n, alpha="ab"):
    return "".join(rng.choice(alpha) for _ in range(n))


def test_z_algorithm(load):
    m = load("lib/string/z_algorithm.py")
    rng = random.Random(0)
    assert m.z_algorithm("") == []
    for _ in range(300):
        s = rand_str(rng, rng.randint(1, 15))
        expect = []
        for i in range(len(s)):
            k = 0
            while i + k < len(s) and s[k] == s[i + k]:
                k += 1
            expect.append(k)
        assert m.z_algorithm(s) == expect


def test_kmp(load):
    m = load("lib/string/kmp.py")
    rng = random.Random(1)
    for _ in range(300):
        t = rand_str(rng, rng.randint(0, 20))
        p = rand_str(rng, rng.randint(1, 4))
        assert m.find_all(t, p) == [i for i in range(len(t) - len(p) + 1) if t[i : i + len(p)] == p]
        s = rand_str(rng, rng.randint(1, 12))
        pi = m.prefix_function(s)
        for i in range(len(s)):
            u = s[: i + 1]
            assert pi[i] == max(k for k in range(i + 1) if u[:k] == u[len(u) - k :])


def test_rolling_hash(load):
    m = load("lib/string/rolling_hash.py")
    rng = random.Random(2)
    for _ in range(50):
        s = rand_str(rng, 20)
        t = rand_str(rng, 20)
        hs = m.RollingHash(s)
        ht = m.RollingHash(t, base=hs.base)
        for _ in range(50):
            l1 = rng.randint(0, 20)
            r1 = rng.randint(l1, 20)
            l2 = rng.randint(0, 20)
            r2 = rng.randint(l2, 20)
            assert (hs.get(l1, r1) == ht.get(l2, r2)) == (s[l1:r1] == t[l2:r2])


def test_manacher(load):
    m = load("lib/string/manacher.py")
    rng = random.Random(3)
    assert m.longest_palindromes("") == []
    for _ in range(300):
        s = rand_str(rng, rng.randint(1, 15))
        n = len(s)
        res = m.longest_palindromes(s)
        assert len(res) == 2 * n - 1
        for c in range(2 * n - 1):
            best = 0
            for length in range(0, 2 * n + 1):
                if (length % 2) != (c % 2 == 0):
                    continue
                lo = c // 2 - (length - 1) // 2 if c % 2 == 0 else c // 2 - length // 2 + 1
                hi = lo + length
                if 0 <= lo and hi <= n and s[lo:hi] == s[lo:hi][::-1]:
                    best = max(best, length)
            assert res[c] == best
