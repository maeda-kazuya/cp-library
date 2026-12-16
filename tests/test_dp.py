import itertools
import random


def test_lis(load):
    m = load("lib/dp/lis.py")
    rng = random.Random(0)
    assert m.lis([]) == (0, [])
    for _ in range(300):
        a = [rng.randint(0, 6) for _ in range(rng.randint(1, 9))]
        for strict in (True, False):
            ok = (lambda s: all(x < y for x, y in zip(s, s[1:]))) if strict else \
                 (lambda s: all(x <= y for x, y in zip(s, s[1:])))
            best = max(k for k in range(len(a) + 1) for c in itertools.combinations(a, k) if ok(c))
            length, seq = m.lis(a, strict)
            assert length == best == len(seq) and ok(seq)
            it = iter(a)
            assert all(x in it for x in seq)  # 部分列であること


def test_knapsack(load):
    m = load("lib/dp/knapsack.py")
    rng = random.Random(1)
    for _ in range(200):
        items = [(rng.randint(1, 6), rng.randint(0, 10)) for _ in range(rng.randint(0, 6))]
        W = rng.randint(0, 15)
        best01 = max(
            sum(v for _, v in c)
            for k in range(len(items) + 1)
            for c in itertools.combinations(items, k)
            if sum(w for w, _ in c) <= W
        )
        assert m.knapsack_01(items, W) == best01 == m.knapsack_01_by_value(items, W)
        dp = [0] * (W + 1)
        for c in range(W + 1):
            for w, v in items:
                if w <= c:
                    dp[c] = max(dp[c], dp[c - w] + v)
        assert m.knapsack_unbounded(items, W) == dp[W]


def test_digit_dp(load):
    m = load("lib/dp/digit_dp.py")
    for N in [1, 9, 10, 99, 1000, 1234]:
        for D in [1, 2, 3, 7]:
            expect = sum(sum(map(int, str(x))) % D == 0 for x in range(1, N + 1))
            assert m.count_digit_sum_multiple(N, D) == expect
    assert m.count_digit_sum_multiple(30, 4) == 6  # EDPC S サンプル 1


def test_interval_dp(load):
    m = load("lib/dp/interval_dp.py")
    assert m.min_merge_cost([10, 20, 30, 40]) == 190  # EDPC N サンプル
    assert m.min_merge_cost([10, 10, 10, 10, 10]) == 120
    assert m.min_merge_cost([7]) == 0 and m.min_merge_cost([]) == 0
