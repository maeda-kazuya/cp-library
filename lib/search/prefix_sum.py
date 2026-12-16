"""累積和

- prefix_sum(a): s[i] = a[0] + ... + a[i-1]（長さ n+1）。区間和 a[l:r] = s[r] - s[l]
  itertools.accumulate(a, initial=0) でも同じ
- prefix_sum_2d(grid): S[i][j] = grid[0:i][0:j] の和
  矩形和 grid[y1:y2][x1:x2] = rect_sum(S, y1, x1, y2, x2)
"""
from itertools import accumulate


def prefix_sum(a):
    return list(accumulate(a, initial=0))


def prefix_sum_2d(grid):
    h = len(grid)
    w = len(grid[0]) if h else 0
    S = [[0] * (w + 1) for _ in range(h + 1)]
    for i in range(h):
        row, prev, cur = grid[i], S[i], S[i + 1]
        for j in range(w):
            cur[j + 1] = cur[j] + prev[j + 1] - prev[j] + row[j]
    return S


def rect_sum(S, y1, x1, y2, x2):
    return S[y2][x2] - S[y1][x2] - S[y2][x1] + S[y1][x1]
