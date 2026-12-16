"""最長増加部分列 (LIS)

lis(a, strict=True) -> (length, sequence)
- strict=True: 狭義単調増加、False: 広義単調増加
- 復元した部分列も返す
O(n log n)
"""
from bisect import bisect_left, bisect_right


def lis(a, strict=True):
    find = bisect_left if strict else bisect_right
    tails = []
    tail_idx = []
    prev = [-1] * len(a)
    for i, x in enumerate(a):
        k = find(tails, x)
        if k == len(tails):
            tails.append(x)
            tail_idx.append(i)
        else:
            tails[k] = x
            tail_idx[k] = i
        prev[i] = tail_idx[k - 1] if k else -1
    seq = []
    i = tail_idx[-1] if tail_idx else -1
    while i != -1:
        seq.append(a[i])
        i = prev[i]
    return len(tails), seq[::-1]
