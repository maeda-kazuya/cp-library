# cp-library

**English** | [日本語](#日本語)

## English

A Python library for competitive programming (AtCoder, LeetCode and other judges).

### Usage

- Every file in `lib/` is a **self-contained snippet**. Copy the whole file and paste it into your submission.
- For AtCoder, copy `template.py` and write your solution in `main()`, with snippets pasted above it. Choose **PyPy** as the submission language when available.
- For LeetCode, paste the functions or classes above `class Solution`.
- See [docs/usage.md](docs/usage.md) (Japanese) for a step-by-step guide and Python/PyPy tips.

### Snippet conventions

1. No dependencies other than the standard library (snippets never import each other)
2. Only definitions at the top level. Examples live in the docstring or under `if __name__ == "__main__":`
3. A docstring at the top describes usage, complexity and examples
4. Problem-specific solutions live in `examples/`
5. Written to be fast on PyPy (no deep recursion)

### Snippets

| File | Description |
|---|---|
| [`lib/dp/digit_dp.py`](lib/dp/digit_dp.py) | Digit DP template |
| [`lib/dp/interval_dp.py`](lib/dp/interval_dp.py) | Interval DP template |
| [`lib/dp/knapsack.py`](lib/dp/knapsack.py) | Knapsack problems (0-1, unbounded, by value) |
| [`lib/dp/lis.py`](lib/dp/lis.py) | Longest increasing subsequence with restoration |
| [`lib/ds/fenwick_tree.py`](lib/ds/fenwick_tree.py) | Fenwick tree (binary indexed tree) |
| [`lib/ds/lazy_segment_tree.py`](lib/ds/lazy_segment_tree.py) | Lazy segment tree (range apply, range query) |
| [`lib/ds/segment_tree.py`](lib/ds/segment_tree.py) | Segment tree (iterative, generic monoid) |
| [`lib/ds/sorted_multiset.py`](lib/ds/sorted_multiset.py) | Sorted multiset (square-root decomposition, like C++ `std::multiset`) |
| [`lib/ds/trie.py`](lib/ds/trie.py) | Trie (prefix tree) |
| [`lib/ds/union_find.py`](lib/ds/union_find.py) | Union-Find (disjoint set union) |
| [`lib/ds/union_find_dict.py`](lib/ds/union_find_dict.py) | Union-Find with arbitrary hashable keys |
| [`lib/graph/bellman_ford.py`](lib/graph/bellman_ford.py) | Bellman-Ford (shortest paths with negative edges) |
| [`lib/graph/bfs.py`](lib/graph/bfs.py) | Breadth-first search (graph and grid) |
| [`lib/graph/bipartite.py`](lib/graph/bipartite.py) | Bipartite check (2-coloring) |
| [`lib/graph/dijkstra.py`](lib/graph/dijkstra.py) | Dijkstra (single-source shortest paths, non-negative weights) |
| [`lib/graph/euler_tour.py`](lib/graph/euler_tour.py) | Euler tour (subtrees as ranges) |
| [`lib/graph/kruskal.py`](lib/graph/kruskal.py) | Minimum spanning tree (Kruskal) |
| [`lib/graph/lca.py`](lib/graph/lca.py) | Lowest common ancestor (binary lifting) |
| [`lib/graph/scc.py`](lib/graph/scc.py) | Strongly connected components (Kosaraju, iterative) |
| [`lib/graph/topological_sort.py`](lib/graph/topological_sort.py) | Topological sort (Kahn) |
| [`lib/graph/tree_diameter.py`](lib/graph/tree_diameter.py) | Tree diameter |
| [`lib/graph/warshall_floyd.py`](lib/graph/warshall_floyd.py) | Floyd-Warshall (all-pairs shortest paths) |
| [`lib/graph/zero_one_bfs.py`](lib/graph/zero_one_bfs.py) | 0-1 BFS |
| [`lib/math/combination.py`](lib/math/combination.py) | Binomial coefficients nCr mod p |
| [`lib/math/divisors.py`](lib/math/divisors.py) | Divisors |
| [`lib/math/euler_phi.py`](lib/math/euler_phi.py) | Euler's totient function |
| [`lib/math/ext_gcd.py`](lib/math/ext_gcd.py) | Extended Euclid and Chinese remainder theorem |
| [`lib/math/gcd_lcm.py`](lib/math/gcd_lcm.py) | GCD and LCM of lists |
| [`lib/math/matrix.py`](lib/math/matrix.py) | Matrix multiplication and power (mod) |
| [`lib/math/modinv.py`](lib/math/modinv.py) | Modular inverse |
| [`lib/math/prime_factorization.py`](lib/math/prime_factorization.py) | Prime factorization (trial division) |
| [`lib/math/sieve.py`](lib/math/sieve.py) | Sieve of Eratosthenes |
| [`lib/math/spf.py`](lib/math/spf.py) | Smallest prime factor sieve |
| [`lib/search/binary_search.py`](lib/search/binary_search.py) | Binary search (integer and real) |
| [`lib/search/bit_search.py`](lib/search/bit_search.py) | Bit brute force (subset enumeration) |
| [`lib/search/compress.py`](lib/search/compress.py) | Coordinate compression |
| [`lib/search/permutation.py`](lib/search/permutation.py) | Permutations (`next_permutation`, unique permutations) |
| [`lib/search/prefix_sum.py`](lib/search/prefix_sum.py) | 1D and 2D prefix sums |
| [`lib/search/two_pointers.py`](lib/search/two_pointers.py) | Two pointers |
| [`lib/string/kmp.py`](lib/string/kmp.py) | KMP (prefix function, pattern search) |
| [`lib/string/manacher.py`](lib/string/manacher.py) | Manacher (longest palindromes) |
| [`lib/string/rolling_hash.py`](lib/string/rolling_hash.py) | Rolling hash (mod 2^61 - 1) |
| [`lib/string/z_algorithm.py`](lib/string/z_algorithm.py) | Z-algorithm |
| [`lib/util/grid.py`](lib/util/grid.py) | Grid helpers (neighbors, rotation, input) |
| [`lib/util/leetcode.py`](lib/util/leetcode.py) | LeetCode helpers (TreeNode / ListNode from list notation) |

### Directory layout

| Directory | Contents |
|---|---|
| `lib/ds/` | Data structures (Union-Find, BIT, segment trees, ...) |
| `lib/graph/` | Graph algorithms |
| `lib/math/` | Number theory and combinatorics |
| `lib/search/` | Binary search and brute force |
| `lib/string/` | String algorithms |
| `lib/dp/` | Dynamic programming |
| `lib/util/` | I/O and LeetCode helpers |
| `examples/` | Solutions to specific problems |
| `ref/` | Practice problem links by topic |
| `go/` | Go template |
| `tests/` | pytest tests |

### Tests

```bash
pip install pytest
python -m pytest -q
```

GitHub Actions runs the tests on both CPython 3.11 and PyPy 3.10.

## 日本語

[English](#english) | **日本語**

AtCoder / LeetCode などで使う、Python の競技プログラミング用ライブラリ。

### 使い方

- `lib/` の各ファイルは **自己完結したスニペット**。必要なファイルの中身をそのまま提出コードに貼り付けて使う。
- AtCoder では `template.py` をコピーして `main()` に解答を書く。
- LeetCode では `class Solution` の外（上）に関数・クラスを貼り付ける。
- 詳しい使い方と注意点は [docs/usage.md](docs/usage.md) を参照。

### スニペットの規約

1. 標準ライブラリ以外に依存しない（他のスニペットも import しない）
2. トップレベルは定義のみ。動作例は docstring か `if __name__ == "__main__":` に書く
3. 先頭 docstring に「概要・計算量・使用例・関連問題」を書く
4. 問題固有の解答コードは `examples/` に置く
5. PyPy で速い書き方を優先する（深い再帰を避ける）

### スニペット一覧

| ファイル | 内容 |
|---|---|
| [`lib/dp/digit_dp.py`](lib/dp/digit_dp.py) | 桁 DP のひな形 |
| [`lib/dp/interval_dp.py`](lib/dp/interval_dp.py) | 区間 DP のひな形 |
| [`lib/dp/knapsack.py`](lib/dp/knapsack.py) | ナップサック問題 |
| [`lib/dp/lis.py`](lib/dp/lis.py) | 最長増加部分列 (LIS) |
| [`lib/ds/fenwick_tree.py`](lib/ds/fenwick_tree.py) | Fenwick Tree (Binary Indexed Tree) |
| [`lib/ds/lazy_segment_tree.py`](lib/ds/lazy_segment_tree.py) | 遅延評価セグメント木（区間作用・区間取得） |
| [`lib/ds/segment_tree.py`](lib/ds/segment_tree.py) | セグメント木（非再帰、モノイドを引数で渡す） |
| [`lib/ds/sorted_multiset.py`](lib/ds/sorted_multiset.py) | SortedMultiset（平方分割による順序付き多重集合） |
| [`lib/ds/trie.py`](lib/ds/trie.py) | Trie（接頭辞木） |
| [`lib/ds/union_find.py`](lib/ds/union_find.py) | Union-Find（素集合データ構造） |
| [`lib/ds/union_find_dict.py`](lib/ds/union_find_dict.py) | Union-Find（任意のハッシュ可能なキー版） |
| [`lib/graph/bellman_ford.py`](lib/graph/bellman_ford.py) | ベルマンフォード法（負の辺を含む単一始点最短路） |
| [`lib/graph/bfs.py`](lib/graph/bfs.py) | 幅優先探索 (BFS) |
| [`lib/graph/bipartite.py`](lib/graph/bipartite.py) | 二部グラフ判定（2 彩色） |
| [`lib/graph/dijkstra.py`](lib/graph/dijkstra.py) | ダイクストラ法（非負重みの単一始点最短路） |
| [`lib/graph/euler_tour.py`](lib/graph/euler_tour.py) | オイラーツアー（部分木を区間に変換） |
| [`lib/graph/kruskal.py`](lib/graph/kruskal.py) | 最小全域木（クラスカル法） |
| [`lib/graph/lca.py`](lib/graph/lca.py) | 最小共通祖先 LCA（ダブリング） |
| [`lib/graph/scc.py`](lib/graph/scc.py) | 強連結成分分解（Kosaraju, 非再帰） |
| [`lib/graph/topological_sort.py`](lib/graph/topological_sort.py) | トポロジカルソート（Kahn のアルゴリズム） |
| [`lib/graph/tree_diameter.py`](lib/graph/tree_diameter.py) | 木の直径 |
| [`lib/graph/warshall_floyd.py`](lib/graph/warshall_floyd.py) | ワーシャルフロイド法（全点対最短路） |
| [`lib/graph/zero_one_bfs.py`](lib/graph/zero_one_bfs.py) | 0-1 BFS（辺の重みが 0 か 1 の最短路） |
| [`lib/math/combination.py`](lib/math/combination.py) | 二項係数 nCr mod p（p は素数） |
| [`lib/math/divisors.py`](lib/math/divisors.py) | 約数 |
| [`lib/math/euler_phi.py`](lib/math/euler_phi.py) | オイラーのφ関数（n 以下で n と互いに素な正整数の個数） |
| [`lib/math/ext_gcd.py`](lib/math/ext_gcd.py) | 拡張ユークリッドの互除法・中国剰余定理 |
| [`lib/math/gcd_lcm.py`](lib/math/gcd_lcm.py) | 最大公約数・最小公倍数 |
| [`lib/math/matrix.py`](lib/math/matrix.py) | 行列の積・累乗（mod 付き） |
| [`lib/math/modinv.py`](lib/math/modinv.py) | mod 逆元 |
| [`lib/math/prime_factorization.py`](lib/math/prime_factorization.py) | 素因数分解（試し割り） |
| [`lib/math/sieve.py`](lib/math/sieve.py) | エラトステネスの篩 |
| [`lib/math/spf.py`](lib/math/spf.py) | 最小素因数篩 (Smallest Prime Factor) |
| [`lib/search/binary_search.py`](lib/search/binary_search.py) | 二分探索 |
| [`lib/search/bit_search.py`](lib/search/bit_search.py) | bit 全探索 |
| [`lib/search/compress.py`](lib/search/compress.py) | 座標圧縮 |
| [`lib/search/permutation.py`](lib/search/permutation.py) | 順列 |
| [`lib/search/prefix_sum.py`](lib/search/prefix_sum.py) | 累積和 |
| [`lib/search/two_pointers.py`](lib/search/two_pointers.py) | 尺取り法 |
| [`lib/string/kmp.py`](lib/string/kmp.py) | KMP 法 |
| [`lib/string/manacher.py`](lib/string/manacher.py) | Manacher のアルゴリズム（回文半径） |
| [`lib/string/rolling_hash.py`](lib/string/rolling_hash.py) | ローリングハッシュ（mod 2^61 - 1、基数はランダム） |
| [`lib/string/z_algorithm.py`](lib/string/z_algorithm.py) | Z-algorithm |
| [`lib/util/grid.py`](lib/util/grid.py) | グリッド問題のユーティリティ |
| [`lib/util/leetcode.py`](lib/util/leetcode.py) | LeetCode のローカル実行用ヘルパー |

### ディレクトリ構成

| ディレクトリ | 内容 |
|---|---|
| `lib/ds/` | データ構造（Union-Find, BIT, セグメント木 など） |
| `lib/graph/` | グラフアルゴリズム |
| `lib/math/` | 整数論・組合せ |
| `lib/search/` | 二分探索・全探索 |
| `lib/string/` | 文字列アルゴリズム |
| `lib/dp/` | DP |
| `lib/util/` | 入出力・LeetCode 用ヘルパー |
| `examples/` | 問題ごとの解答例 |
| `ref/` | トピック別の練習問題リンク |
| `go/` | Go 用テンプレート |
| `tests/` | pytest によるテスト |

### テスト

```bash
pip install pytest
python -m pytest -q
```

GitHub Actions で CPython 3.11 と PyPy 3.10 の両方で実行する。
