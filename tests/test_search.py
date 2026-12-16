import itertools


def test_binary_search(load):
    m = load("lib/search/binary_search.py")
    for k in range(0, 200):
        assert m.binary_search(0, 10**6, lambda x: x * x <= k) == int(k**0.5)
    # ok > ng の向き: x*x >= k を満たす最小の x
    assert m.binary_search(100, -1, lambda x: x * x >= 50) == 8
    assert abs(m.binary_search_float(0, 10, lambda x: x * x <= 2) - 2**0.5) < 1e-9


def test_permutation(load):
    m = load("lib/search/permutation.py")
    for s in ["", "A", "ABC", "AAB", "ABBC"]:
        expect = sorted(set(itertools.permutations(s)))
        assert [tuple(p) for p in m.unique_permutations(s)] == expect
    a = [3, 2, 1]
    assert m.next_permutation(a) is False


def test_bit_search(load):
    m = load("lib/search/bit_search.py")
    a = [1, 2, 3]
    assert [s for _, s in m.subsets(a)] == [[], [1], [2], [1, 2], [3], [1, 3], [2, 3], [1, 2, 3]]
    assert sorted(m.sub_masks(0b101)) == [0b000, 0b001, 0b100, 0b101]


def test_compress(load):
    m = load("lib/search/compress.py")
    assert m.compress([100, 5, 100, 30]) == ([2, 0, 2, 1], [5, 30, 100])


def test_prefix_sum(load):
    import random
    m = load("lib/search/prefix_sum.py")
    rng = random.Random(0)
    a = [rng.randint(-5, 5) for _ in range(10)]
    s = m.prefix_sum(a)
    assert all(s[r] - s[l] == sum(a[l:r]) for l in range(11) for r in range(l, 11))
    g = [[rng.randint(0, 9) for _ in range(5)] for _ in range(4)]
    S = m.prefix_sum_2d(g)
    for y1 in range(5):
        for y2 in range(y1, 5):
            for x1 in range(6):
                for x2 in range(x1, 6):
                    assert m.rect_sum(S, y1, x1, y2, x2) == sum(sum(r[x1:x2]) for r in g[y1:y2])


def test_two_pointers(load):
    import random
    m = load("lib/search/two_pointers.py")
    rng = random.Random(1)
    for _ in range(200):
        a = [rng.randint(0, 5) for _ in range(rng.randint(0, 10))]
        k = rng.randint(0, 12)
        n = len(a)
        expect = sum(sum(a[l:r]) <= k for l in range(n) for r in range(l + 1, n + 1))
        assert m.count_subarrays_sum_at_most(a, k) == expect
