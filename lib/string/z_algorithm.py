"""Z-algorithm

z[i] = s と s[i:] の最長共通接頭辞の長さ（z[0] = len(s)）。O(n)
パターン検索: z_algorithm(pattern + "\0" + text) で z[i] >= len(pattern) の位置。
"""


def z_algorithm(s):
    n = len(s)
    if n == 0:
        return []
    z = [0] * n
    z[0] = n
    l = r = 0
    for i in range(1, n):
        if i < r:
            z[i] = min(r - i, z[i - l])
        while i + z[i] < n and s[z[i]] == s[i + z[i]]:
            z[i] += 1
        if i + z[i] > r:
            l, r = i, i + z[i]
    return z
