# AOJ ALDS1_12_B / ALDS1_12_C: Single Source Shortest Path
# https://onlinejudge.u-aizu.ac.jp/courses/lesson/1/ALDS1/12/ALDS1_12_B
# lib/graph/dijkstra.py を貼り付けて使う例
import sys
from heapq import heappop, heappush

INF = float("inf")


def dijkstra(g, s):
    n = len(g)
    dist = [INF] * n
    dist[s] = 0
    hq = [(0, s)]
    while hq:
        d, v = heappop(hq)
        if d > dist[v]:
            continue
        for u, c in g[v]:
            if d + c < dist[u]:
                dist[u] = d + c
                heappush(hq, (dist[u], u))
    return dist


def main():
    data = sys.stdin.read().split()
    n = int(data[0])
    g = [[] for _ in range(n)]
    pos = 1
    for _ in range(n):
        u, k = int(data[pos]), int(data[pos + 1])
        pos += 2
        for _ in range(k):
            g[u].append((int(data[pos]), int(data[pos + 1])))
            pos += 2
    for v, d in enumerate(dijkstra(g, 0)):
        print(v, d)


if __name__ == "__main__":
    main()

'''
5
0 3 2 3 3 1 1 2
1 2 0 2 3 4
2 3 0 3 3 1 4 1
3 4 2 1 0 1 1 4 4 3
4 2 2 1 3 3
'''
