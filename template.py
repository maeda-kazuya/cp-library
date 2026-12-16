"""AtCoder 提出用テンプレート (CPython / PyPy)

使い方: このファイルをコピーし、main() の中に解答を書く。
必要なスニペットは lib/ から main() の上に貼り付ける。
"""
import sys
from collections import Counter, defaultdict, deque
from heapq import heapify, heappop, heappush
from bisect import bisect_left, bisect_right
from itertools import accumulate, combinations, permutations, product

sys.setrecursionlimit(10**6)
input = sys.stdin.readline

INF = float("inf")
MOD = 998244353  # 問題に応じて 10**9 + 7


def ii():
    return int(input())


def mi():
    return map(int, input().split())


def li():
    return list(map(int, input().split()))


def si():
    return input().rstrip("\n")


def main():
    n = ii()
    a = li()
    print(sum(a))


if __name__ == "__main__":
    main()
