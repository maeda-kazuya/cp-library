"""ナップサック問題

- knapsack_01(items, W): 各品物 1 個まで。items = [(weight, value), ...]。O(NW)
- knapsack_unbounded(items, W): 個数制限なし。O(NW)
- knapsack_01_by_value(items, W): 重さが大きく価値が小さいとき（価値の合計 V で DP）。O(NV)
いずれも重さの合計 W 以下での価値の最大値を返す。
"""


def knapsack_01(items, W):
    dp = [0] * (W + 1)
    for w, v in items:
        for c in range(W, w - 1, -1):
            if dp[c - w] + v > dp[c]:
                dp[c] = dp[c - w] + v
    return dp[W]


def knapsack_unbounded(items, W):
    dp = [0] * (W + 1)
    for w, v in items:
        for c in range(w, W + 1):
            if dp[c - w] + v > dp[c]:
                dp[c] = dp[c - w] + v
    return dp[W]


def knapsack_01_by_value(items, W):
    INF = float("inf")
    V = sum(v for _, v in items)
    dp = [INF] * (V + 1)  # dp[v] = 価値 v を得るための最小の重さ
    dp[0] = 0
    for w, v in items:
        for c in range(V, v - 1, -1):
            if dp[c - v] + w < dp[c]:
                dp[c] = dp[c - v] + w
    return max(v for v in range(V + 1) if dp[v] <= W)
