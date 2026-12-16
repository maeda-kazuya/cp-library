import random


def floyd(n, edges):
    INF = float("inf")
    d = [[INF] * n for _ in range(n)]
    for i in range(n):
        d[i][i] = 0
    for u, v, c in edges:
        d[u][v] = min(d[u][v], c)
    for k in range(n):
        for i in range(n):
            for j in range(n):
                if d[i][k] + d[k][j] < d[i][j]:
                    d[i][j] = d[i][k] + d[k][j]
    return d


def test_bfs(load):
    m = load("lib/graph/bfs.py")
    assert m.bfs([[1, 2], [3], [3], [], []], 0) == [0, 1, 1, 2, -1]
    grid = ["..#", ".##", "..."]
    assert m.grid_bfs(grid, 0, 0) == [[0, 1, -1], [1, -1, -1], [2, 3, 4]]


def test_dijkstra_random(load):
    m = load("lib/graph/dijkstra.py")
    rng = random.Random(0)
    for _ in range(200):
        n = rng.randint(1, 8)
        edges = [(rng.randrange(n), rng.randrange(n), rng.randint(0, 10)) for _ in range(rng.randint(0, 20))]
        g = [[] for _ in range(n)]
        for u, v, c in edges:
            g[u].append((v, c))
        expect = floyd(n, edges)
        for s in range(n):
            dist, prev = m.dijkstra(g, s)
            assert dist == expect[s]
            for t in range(n):
                if dist[t] != float("inf"):
                    path = m.restore_path(prev, t)
                    assert path[0] == s and path[-1] == t


def test_topological_sort(load):
    m = load("lib/graph/topological_sort.py")
    rng = random.Random(1)
    for _ in range(200):
        n = rng.randint(1, 8)
        perm = list(range(n))
        rng.shuffle(perm)
        edges = []
        for _ in range(rng.randint(0, 15)):
            i, j = sorted(rng.sample(range(n), 2)) if n >= 2 else (0, 0)
            if i != j:
                edges.append((perm[i], perm[j]))
        for lex in (False, True):
            order = m.topological_sort(n, edges, lexicographic=lex)
            pos = {v: i for i, v in enumerate(order)}
            assert sorted(order) == list(range(n))
            assert all(pos[u] < pos[v] for u, v in edges)
    assert m.topological_sort(3, [(0, 1), (1, 2), (2, 0)]) is None
    assert m.topological_sort(3, [(2, 0)], lexicographic=True) == [1, 2, 0]
