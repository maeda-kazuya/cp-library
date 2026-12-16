"""桁 DP のひな形

count_digit_sum_multiple(N, D): 1 以上 N 以下で、各桁の和が D の倍数である整数の個数
（EDPC S - Digit Sum）。状態を問題に合わせて書き換えて使う。
O(桁数 * 状態数 * 10)

dp[tight][state]:
- tight=1: ここまで N と同じ桁（次の桁は N の桁以下に制限される）
- tight=0: ここまでで N より小さいことが確定（次の桁は 0..9 自由）
"""


def count_digit_sum_multiple(N, D, mod=None):
    digits = list(map(int, str(N)))
    dp = [[0] * D for _ in range(2)]
    dp[1][0] = 1
    for d in digits:
        ndp = [[0] * D for _ in range(2)]
        for tight in range(2):
            for s in range(D):
                cnt = dp[tight][s]
                if not cnt:
                    continue
                for x in range(d + 1 if tight else 10):
                    nt = 1 if tight and x == d else 0
                    ns = (s + x) % D
                    ndp[nt][ns] += cnt
                    if mod:
                        ndp[nt][ns] %= mod
        dp = ndp
    res = dp[0][0] + dp[1][0] - 1  # 0 を除く
    return res % mod if mod else res
