"""幅優先探索 (BFS)

- bfs(g, s): 隣接リスト g 上の始点 s からの最短距離（辺の重み 1）。到達不能は -1。O(V + E)
- grid_bfs(grid, sy, sx, wall="#"): グリッド上の (sy, sx) からの最短距離。到達不能は -1。O(HW)

使用例:
    g = [[1, 2], [3], [3], []]
    bfs(g, 0)  # [0, 1, 1, 2]

関連問題: ref/bfs.md
"""
from collections import deque


def bfs(g, s):
    dist = [-1] * len(g)
    dist[s] = 0
    q = deque([s])
    while q:
        v = q.popleft()
        for u in g[v]:
            if dist[u] == -1:
                dist[u] = dist[v] + 1
                q.append(u)
    return dist


def grid_bfs(grid, sy, sx, wall="#"):
    h, w = len(grid), len(grid[0])
    dist = [[-1] * w for _ in range(h)]
    dist[sy][sx] = 0
    q = deque([(sy, sx)])
    while q:
        y, x = q.popleft()
        d = dist[y][x] + 1
        for ny, nx in ((y + 1, x), (y - 1, x), (y, x + 1), (y, x - 1)):
            if 0 <= ny < h and 0 <= nx < w and grid[ny][nx] != wall and dist[ny][nx] == -1:
                dist[ny][nx] = d
                q.append((ny, nx))
    return dist
