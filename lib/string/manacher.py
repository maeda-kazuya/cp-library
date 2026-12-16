"""Manacher のアルゴリズム（回文半径）

longest_palindromes(s) -> list
- 長さ 2n-1 のリスト。res[2i] は s[i] を中心とする最長回文の長さ（奇数長）、
  res[2i+1] は s[i] と s[i+1] の間を中心とする最長回文の長さ（偶数長）。O(n)
- 最長回文部分文字列の長さ: max(res)
"""


def longest_palindromes(s):
    n = len(s)
    if n == 0:
        return []
    t = []
    for c in s:
        t.append(None)
        t.append(c)
    t.append(None)
    m = len(t)
    rad = [0] * m
    i = j = 0
    while i < m:
        while i - j >= 0 and i + j < m and t[i - j] == t[i + j]:
            j += 1
        rad[i] = j
        k = 1
        while i - k >= 0 and k + rad[i - k] < j:
            rad[i + k] = rad[i - k]
            k += 1
        i += k
        j -= k
    return [rad[i] - 1 for i in range(1, m - 1)]
