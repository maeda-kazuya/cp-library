"""二分探索

めぐる式: pred(ok) が True、pred(ng) が False のとき、境界の ok 側を返す。
pred は ok 側で True、ng 側で False の単調な関数であること。O(log |ok - ng|)

    # pred(x) = x*x <= 10 を満たす最大の x
    binary_search(0, 10, lambda x: x * x <= 10)  # 3

ソート済みリストの検索は標準ライブラリ bisect を使う:
    bisect_left(a, x)   # x 以上の最初の位置（x を挿入する位置）
    bisect_right(a, x)  # x より大きい最初の位置
    bisect_right(a, x) - bisect_left(a, x)  # x の個数

実数の場合は binary_search_float（回数固定）を使う。
"""


def binary_search(ok, ng, pred):
    while abs(ok - ng) > 1:
        mid = (ok + ng) // 2
        if pred(mid):
            ok = mid
        else:
            ng = mid
    return ok


def binary_search_float(ok, ng, pred, iterations=100):
    for _ in range(iterations):
        mid = (ok + ng) / 2
        if pred(mid):
            ok = mid
        else:
            ng = mid
    return ok
