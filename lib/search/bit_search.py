"""bit 全探索

n 個の要素から部分集合を全列挙する。O(2^n * n)（n <= 20 程度）

    for mask in range(1 << n):
        chosen = [a[i] for i in range(n) if mask >> i & 1]

itertools.product((0, 1), repeat=n) や itertools.combinations でも書ける。
subsets(a) は部分集合を (mask, 要素リスト) で列挙するジェネレータ。
sub_masks(mask) は mask の部分集合（mask 自身と 0 を含む）を降順に列挙する（全体で O(3^n)）。

関連問題: ref/bit_search.md
"""


def subsets(a):
    n = len(a)
    for mask in range(1 << n):
        yield mask, [a[i] for i in range(n) if mask >> i & 1]


def sub_masks(mask):
    s = mask
    while True:
        yield s
        if s == 0:
            return
        s = (s - 1) & mask
