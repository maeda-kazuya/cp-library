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
