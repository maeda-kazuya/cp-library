"""最大公約数・最小公倍数

Python 3.9+ では math.gcd / math.lcm が可変長引数に対応しているので、まずはそれを使う:
    from math import gcd, lcm
    gcd(12, 18, 24)  # 6
    lcm(2, 3, 4)     # 12

リストに対しては gcd_list / lcm_list を使う（空リストはそれぞれ 0 / 1）。
"""
from functools import reduce
from math import gcd


def gcd_list(a):
    return reduce(gcd, a, 0)


def lcm_list(a):
    return reduce(lambda x, y: x // gcd(x, y) * y, a, 1)
