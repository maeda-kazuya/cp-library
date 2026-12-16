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


def test_fenwick_tree(load):
    m = load("lib/ds/fenwick_tree.py")
    rng = random.Random(1)
    for _ in range(50):
        n = rng.randint(1, 30)
        a = [0] * n
        ft = m.FenwickTree(n)
        for _ in range(50):
            i, x = rng.randrange(n), rng.randint(0, 5)
            a[i] += x
            ft.add(i, x)
            l = rng.randint(0, n)
            r = rng.randint(l, n)
            assert ft.range_sum(l, r) == sum(a[l:r])
            w = rng.randint(0, sum(a) + 1)
            expect = next((i for i in range(n) if sum(a[: i + 1]) >= w), n) if w > 0 else 0
            assert ft.lower_bound(w) == expect


def test_segment_tree(load):
    m = load("lib/ds/segment_tree.py")
    rng = random.Random(2)
    INF = float("inf")
    for _ in range(50):
        n = rng.randint(1, 20)
        a = [rng.randint(0, 50) for _ in range(n)]
        st = m.SegmentTree(a, min, INF)
        sm = m.SegmentTree(a, lambda x, y: x + y, 0)
        for _ in range(50):
            i, x = rng.randrange(n), rng.randint(0, 50)
            a[i] = x
            st.set(i, x)
            sm.set(i, x)
            assert st.get(i) == x
            l = rng.randint(0, n)
            r = rng.randint(l, n)
            assert st.prod(l, r) == min(a[l:r], default=INF)
            assert sm.prod(l, r) == sum(a[l:r])
            lim = rng.randint(0, 200)
            f = lambda s: s <= lim
            assert sm.max_right(l, f) == max(k for k in range(l, n + 1) if sum(a[l:k]) <= lim)
            assert sm.min_left(r, f) == min(k for k in range(0, r + 1) if sum(a[k:r]) <= lim)
        assert sm.all_prod() == sum(a)


def test_lazy_segment_tree(load):
    m = load("lib/ds/lazy_segment_tree.py")
    rng = random.Random(3)
    INF = float("inf")
    for _ in range(50):
        n = rng.randint(1, 20)
        a = [rng.randint(-10, 10) for _ in range(n)]
        mn = m.LazySegmentTree(a[:], min, INF, lambda f, x: x + f, lambda f, g: f + g, 0)
        sm = m.LazySegmentTree(
            [(v, 1) for v in a],
            lambda x, y: (x[0] + y[0], x[1] + y[1]), (0, 0),
            lambda f, x: (x[0] + f * x[1], x[1]), lambda f, g: f + g, 0,
        )
        for _ in range(50):
            l = rng.randint(0, n)
            r = rng.randint(l, n)
            if rng.random() < 0.5:
                f = rng.randint(-5, 5)
                for i in range(l, r):
                    a[i] += f
                mn.apply(l, r, f)
                sm.apply(l, r, f)
            elif rng.random() < 0.3:
                i, x = rng.randrange(n), rng.randint(-10, 10)
                a[i] = x
                mn.set(i, x)
                sm.set(i, (x, 1))
            assert mn.prod(l, r) == min(a[l:r], default=INF)
            assert sm.prod(l, r)[0] == sum(a[l:r])
            i = rng.randrange(n)
            assert mn.get(i) == a[i]


def test_sorted_multiset(load):
    m = load("lib/ds/sorted_multiset.py")
    m.SortedMultiset.BUCKET_MAX = 4  # 分割処理もテストする
    rng = random.Random(4)
    for _ in range(30):
        ref = [rng.randint(0, 20) for _ in range(rng.randint(0, 10))]
        s = m.SortedMultiset(ref)
        ref.sort()
        for _ in range(200):
            op = rng.randrange(4)
            x = rng.randint(0, 20)
            if op == 0:
                s.add(x)
                ref.append(x)
                ref.sort()
            elif op == 1:
                assert s.discard(x) == (x in ref)
                if x in ref:
                    ref.remove(x)
            elif op == 2 and ref:
                k = rng.randrange(-len(ref), len(ref))
                assert s.pop(k) == ref.pop(k)
            assert list(s) == ref and len(s) == len(ref)
            assert (x in s) == (x in ref) and s.count(x) == ref.count(x)
            assert s.index(x) == sum(v < x for v in ref)
            assert s.index_right(x) == sum(v <= x for v in ref)
            assert s.lt(x) == max((v for v in ref if v < x), default=None)
            assert s.le(x) == max((v for v in ref if v <= x), default=None)
            assert s.gt(x) == min((v for v in ref if v > x), default=None)
            assert s.ge(x) == min((v for v in ref if v >= x), default=None)
            if ref:
                k = rng.randrange(-len(ref), len(ref))
                assert s[k] == ref[k]


def test_trie(load):
    m = load("lib/ds/trie.py")
    t = m.Trie()
    words = ["apple", "app", "app", "banana", "ban", ""]
    for w in words:
        t.insert(w)
    for q in ["app", "apple", "ban", "b", "", "x", "apples"]:
        assert t.count(q) == words.count(q)
        assert t.count_prefix(q) == sum(w.startswith(q) for w in words)
