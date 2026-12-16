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


def random_graph(rng, n, m, wmin=0, wmax=10):
    return [(rng.randrange(n), rng.randrange(n), rng.randint(wmin, wmax)) for _ in range(m)]


def random_tree(rng, n):
    return [(rng.randrange(i), i) for i in range(1, n)]


def test_zero_one_bfs(load):
    m = load("lib/graph/zero_one_bfs.py")
    rng = random.Random(10)
    for _ in range(100):
        n = rng.randint(1, 8)
        edges = random_graph(rng, n, rng.randint(0, 20), 0, 1)
        g = [[] for _ in range(n)]
        for u, v, c in edges:
            g[u].append((v, c))
        d = floyd(n, edges)
        assert m.zero_one_bfs(g, 0) == [x if x != float("inf") else -1 for x in d[0]]


def test_bellman_ford_and_warshall_floyd(load):
    bf = load("lib/graph/bellman_ford.py")
    wf = load("lib/graph/warshall_floyd.py")
    rng = random.Random(11)
    for _ in range(200):
        n = rng.randint(1, 7)
        edges = random_graph(rng, n, rng.randint(0, 12), -3, 10)
        d = wf.warshall_floyd(n, edges)
        neg = [d[v][v] < 0 for v in range(n)]
        ref = floyd(n, edges)
        reach_neg = any(neg[v] and d[0][v] != float("inf") for v in range(n))
        res = bf.bellman_ford(n, edges, 0)
        if reach_neg:
            assert res is None
        else:
            assert res == ref[0] == d[0]
        ninf = bf.bellman_ford_neg_inf(n, edges, 0)
        for t in range(n):
            via_neg = any(neg[v] and d[0][v] != float("inf") and d[v][t] != float("inf") for v in range(n))
            assert ninf[t] == (-float("inf") if via_neg else ref[0][t])


def test_kruskal(load):
    m = load("lib/graph/kruskal.py")
    import itertools
    rng = random.Random(12)
    for _ in range(100):
        n = rng.randint(1, 6)
        edges = [(c, u, v) for u, v, c in random_graph(rng, n, rng.randint(0, 9), 0, 9)]
        total, used = m.kruskal(n, edges)
        # 全探索: 森の辺数が最大となるもののうちコスト最小
        best = None
        for k in range(len(edges) + 1):
            for sub in itertools.combinations(edges, k):
                p = list(range(n))

                def f(x):
                    while p[x] != x:
                        x = p[x]
                    return x

                ok = True
                for c, u, v in sub:
                    if f(u) == f(v):
                        ok = False
                        break
                    p[f(u)] = f(v)
                if ok:
                    key = (-k, sum(c for c, _, _ in sub))
                    best = key if best is None or key < best else best
        assert (-len(used), total) == best


def test_scc(load):
    m = load("lib/graph/scc.py")
    rng = random.Random(13)
    for _ in range(200):
        n = rng.randint(1, 8)
        edges = [(rng.randrange(n), rng.randrange(n)) for _ in range(rng.randint(0, 15))]
        reach = [[i == j for j in range(n)] for i in range(n)]
        for u, v in edges:
            reach[u][v] = True
        for k in range(n):
            for i in range(n):
                for j in range(n):
                    reach[i][j] = reach[i][j] or (reach[i][k] and reach[k][j])
        groups = m.scc(n, edges)
        comp = {}
        for i, grp in enumerate(groups):
            for v in grp:
                comp[v] = i
        assert sorted(comp) == list(range(n))
        for u in range(n):
            for v in range(n):
                assert (comp[u] == comp[v]) == (reach[u][v] and reach[v][u])
        for u, v in edges:
            assert comp[u] <= comp[v]


def test_lca_and_euler_tour(load):
    lm = load("lib/graph/lca.py")
    em = load("lib/graph/euler_tour.py")
    rng = random.Random(14)
    for _ in range(100):
        n = rng.randint(1, 30)
        g = [[] for _ in range(n)]
        parent = [-1] * n
        for p, c in random_tree(rng, n):
            g[p].append(c)
            g[c].append(p)
            parent[c] = p

        def ancestors(v):
            res = [v]
            while parent[res[-1]] != -1:
                res.append(parent[res[-1]])
            return res

        lca = lm.LCA(g, 0)
        for _ in range(20):
            u, v = rng.randrange(n), rng.randrange(n)
            au, av = ancestors(u), ancestors(v)
            expect = next(x for x in au if x in av)
            assert lca.lca(u, v) == expect
            assert lca.dist(u, v) == au.index(expect) + av.index(expect)

        tin, tout, order = em.euler_tour(g, 0)
        assert sorted(order) == list(range(n))
        for v in range(n):
            sub = {u for u in range(n) if v in ancestors(u)}
            assert set(order[tin[v] : tout[v]]) == sub


def test_tree_diameter(load):
    m = load("lib/graph/tree_diameter.py")
    rng = random.Random(15)
    for _ in range(100):
        n = rng.randint(1, 15)
        g = [[] for _ in range(n)]
        edges = []
        for p, c in random_tree(rng, n):
            w = rng.randint(1, 9)
            g[p].append((c, w))
            g[c].append((p, w))
            edges += [(p, c, w), (c, p, w)]
        d = floyd(n, edges)
        length, path = m.tree_diameter(g)
        assert length == max(max(row) for row in d)
        assert d[path[0]][path[-1]] == length and len(set(path)) == len(path)


def test_bipartite(load):
    m = load("lib/graph/bipartite.py")
    assert m.is_bipartite([[1], [0, 2], [1]]) == [0, 1, 0]
    assert m.is_bipartite([[1, 2], [0, 2], [0, 1]]) is None
    rng = random.Random(16)
    import itertools
    for _ in range(100):
        n = rng.randint(1, 7)
        edges = [(rng.randrange(n), rng.randrange(n)) for _ in range(rng.randint(0, 8))]
        g = [[] for _ in range(n)]
        for u, v in edges:
            g[u].append(v)
            g[v].append(u)
        expect = any(all(c[u] != c[v] for u, v in edges) for c in itertools.product((0, 1), repeat=n))
        res = m.is_bipartite(g)
        assert (res is not None) == expect
        if res is not None:
            assert all(res[u] != res[v] for u, v in edges)
