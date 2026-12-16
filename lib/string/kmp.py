"""KMP 法

- prefix_function(s): pi[i] = s[:i+1] の真の接頭辞かつ接尾辞である最長の長さ。O(n)
- find_all(text, pattern): pattern が出現する開始位置のリスト。O(n + m)
- 最小周期: n - pi[n-1]（n がそれで割り切れれば s はその長さの繰り返し）
"""


def prefix_function(s):
    n = len(s)
    pi = [0] * n
    for i in range(1, n):
        k = pi[i - 1]
        while k and s[i] != s[k]:
            k = pi[k - 1]
        if s[i] == s[k]:
            k += 1
        pi[i] = k
    return pi


def find_all(text, pattern):
    if not pattern:
        return list(range(len(text) + 1))
    pi = prefix_function(pattern)
    res = []
    k = 0
    for i, c in enumerate(text):
        while k and c != pattern[k]:
            k = pi[k - 1]
        if c == pattern[k]:
            k += 1
        if k == len(pattern):
            res.append(i - k + 1)
            k = pi[k - 1]
    return res
