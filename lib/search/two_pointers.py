"""尺取り法

count_subarrays_sum_at_most(a, k): 和が k 以下の連続部分列の個数（a は非負）。O(n)
これをひな形として、条件・状態の更新部分を問題に合わせて書き換える。

    r = 0
    state = 初期状態
    for l in range(n):
        while r < n and (a[r] を加えても条件を満たす):
            state に a[r] を加える; r += 1
        ans を [l, r) で更新
        if l == r: r += 1         # 空区間のとき
        else: state から a[l] を除く
"""


def count_subarrays_sum_at_most(a, k):
    n = len(a)
    res = 0
    r = 0
    s = 0
    for l in range(n):
        while r < n and s + a[r] <= k:
            s += a[r]
            r += 1
        res += r - l
        if l == r:
            r += 1
        else:
            s -= a[l]
    return res
