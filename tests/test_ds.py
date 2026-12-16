import random


def test_union_find_random(load):
    m = load("lib/ds/union_find.py")
    md = load("lib/ds/union_find_dict.py")
    rng = random.Random(0)
    for _ in range(100):
        n = rng.randint(1, 20)
        uf, ufd = m.UnionFind(n), md.UnionFindDict()
        label = list(range(n))
        for _ in range(30):
            x, y = rng.randrange(n), rng.randrange(n)
            merged = label[x] != label[y]
            assert uf.union(x, y) == merged
            assert ufd.union(x, y) == merged
            old = label[y]
            label = [label[x] if l == old else l for l in label]
            a, b = rng.randrange(n), rng.randrange(n)
            assert uf.same(a, b) == (label[a] == label[b]) == ufd.same(a, b)
            assert uf.size(a) == label.count(label[a]) == ufd.size(a)
        assert sorted(map(sorted, uf.groups())) == sorted(
            sorted(v for v in range(n) if label[v] == l) for l in set(label)
        )
