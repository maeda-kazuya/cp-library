"""順列

全順列は itertools.permutations を使う（要素が重複すると同じ順列が重複して出る）。
- next_permutation(a): a を辞書順で次の順列に in-place で並べ替え、存在すれば True（C++ と同じ）
- unique_permutations(a): 重複を除いた順列を辞書順に列挙するジェネレータ

使用例:
    list(unique_permutations("AAB"))  # [['A','A','B'], ['A','B','A'], ['B','A','A']]
"""


def next_permutation(a):
    i = len(a) - 2
    while i >= 0 and a[i] >= a[i + 1]:
        i -= 1
    if i < 0:
        return False
    j = len(a) - 1
    while a[j] <= a[i]:
        j -= 1
    a[i], a[j] = a[j], a[i]
    a[i + 1 :] = a[i + 1 :][::-1]
    return True


def unique_permutations(a):
    a = sorted(a)
    while True:
        yield a[:]
        if not next_permutation(a):
            return
