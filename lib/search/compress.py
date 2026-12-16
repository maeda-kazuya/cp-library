"""座標圧縮

compress(a) -> (compressed, values)
- values: a の値をソートして重複を除いたもの
- compressed[i]: a[i] が values の何番目か（0-indexed）
O(n log n)

使用例:
    compress([100, 5, 100, 30])  # ([2, 0, 2, 1], [5, 30, 100])
"""


def compress(a):
    values = sorted(set(a))
    index = {v: i for i, v in enumerate(values)}
    return [index[x] for x in a], values
