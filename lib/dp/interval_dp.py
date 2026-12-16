"""区間 DP のひな形

min_merge_cost(a): 隣り合う 2 つを合体（コスト = 2 つの和）して 1 つにするときの最小コスト
（EDPC N - Slimes）。dp[l][r] = 区間 [l, r) を 1 つにする最小コスト。O(n^3)

区間の長さの短い順にループするのが基本形:
    for length in range(2, n + 1):
        for l in range(n - length + 1):
            r = l + length
            dp[l][r] = min(dp[l][m] + dp[m][r] for m in range(l + 1, r)) + cost(l, r)
"""


def min_merge_cost(a):
    n = len(a)
    s = [0] * (n + 1)
    for i, x in enumerate(a):
        s[i + 1] = s[i] + x
    INF = float("inf")
    dp = [[0 if r - l <= 1 else INF for r in range(n + 1)] for l in range(n + 1)]
    for length in range(2, n + 1):
        for l in range(n - length + 1):
            r = l + length
            dl = dp[l]
            best = INF
            for m in range(l + 1, r):
                v = dl[m] + dp[m][r]
                if v < best:
                    best = v
            dl[r] = best + s[r] - s[l]
    return dp[0][n] if n else 0
