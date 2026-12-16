"""約数

- divisors(n): n の約数を昇順で返す。O(√n)
- num_divisors_table(n): 1..n の各数の約数の個数（table[0] は 0）。O(n log n)

使用例:
    divisors(12)  # [1, 2, 3, 4, 6, 12]
"""


def divisors(n):
    small, large = [], []
    i = 1
    while i * i <= n:
        if n % i == 0:
            small.append(i)
            if i != n // i:
                large.append(n // i)
        i += 1
    return small + large[::-1]


def num_divisors_table(n):
    table = [0] * (n + 1)
    for i in range(1, n + 1):
        for j in range(i, n + 1, i):
            table[j] += 1
    return table
