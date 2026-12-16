"""行列の積・累乗（mod 付き）

- mat_mul(A, B, mod)
- mat_pow(A, k, mod): A^k  O(n^3 log k)

フィボナッチ数の例:
    F = mat_pow([[1, 1], [1, 0]], n, mod)
    fib_n = F[0][1]
"""


def mat_mul(A, B, mod):
    Bt = list(zip(*B))
    return [[sum(a * b for a, b in zip(row, col)) % mod for col in Bt] for row in A]


def mat_pow(A, k, mod):
    n = len(A)
    R = [[int(i == j) for j in range(n)] for i in range(n)]
    while k:
        if k & 1:
            R = mat_mul(R, A, mod)
        A = mat_mul(A, A, mod)
        k >>= 1
    return R
