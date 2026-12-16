# 競プロサイトでの使い方

このライブラリを AtCoder などのコンテストで使うための案内です。
ライブラリはインストール不要で、**必要なファイルの中身をコピーして提出コードに貼り付ける**だけで使えます。

## 1. 基本の流れ（AtCoder）

1. `template.py` をコピーして、新しい解答ファイルを作る
2. 使いたいスニペット（例: `lib/ds/union_find.py`）を開き、中身を丸ごとコピーする
3. 解答ファイルの **`def main():` より上** に貼り付ける
4. `main()` の中に解答を書く
5. 提出言語は **Python (PyPy)** を選ぶ（多くの場合 CPython より大幅に速い）

貼り付け後の例:

```python
import sys
# ...（template.py の import と入力関数）...

class UnionFind:          # ← lib/ds/union_find.py を貼り付けた部分
    ...

def main():
    n, q = mi()
    uf = UnionFind(n)
    for _ in range(q):
        p, a, b = mi()
        if p == 0:
            uf.union(a, b)
        else:
            print("Yes" if uf.same(a, b) else "No")

if __name__ == "__main__":
    main()
```

### 貼り付けのルール

- 各スニペットは他のスニペットに依存しないので、**1 ファイル丸ごと**貼れば動きます
- スニペット内の `import` 文はそのまま残して構いません（重複しても問題ありません）
- 先頭の docstring（`"""..."""`）は消しても構いません
- 使わない関数は消しても構いません
- 複数のスニペットを貼っても、`INF` などの定数がテンプレートの値を上書きしないようにテストで確認しています

### どのファイルを使うか

[README のスニペット一覧](../README.md#スニペット一覧) から探してください。
各ファイルの先頭 docstring に「使い方・計算量・使用例」が書いてあります。

| やりたいこと | ファイル |
|---|---|
| 連結判定・グループ分け | `lib/ds/union_find.py` |
| 区間和・転倒数 | `lib/ds/fenwick_tree.py` |
| 区間最小・区間更新 | `lib/ds/segment_tree.py`, `lib/ds/lazy_segment_tree.py` |
| 順序付き集合（C++ の `multiset`） | `lib/ds/sorted_multiset.py` |
| 最短路 | `lib/graph/bfs.py`, `dijkstra.py`, `zero_one_bfs.py`, `bellman_ford.py`, `warshall_floyd.py` |
| nCr mod p | `lib/math/combination.py` |
| 素数・素因数分解 | `lib/math/sieve.py`, `prime_factorization.py`, `spf.py` |
| 二分探索 | `lib/search/binary_search.py` |
| 文字列検索・回文 | `lib/string/` |

## 2. Python / PyPy で気をつけること

- **入力は `sys.stdin.readline` で読む。** `template.py` では `input` を置き換えてあります。行末の改行が残るので、文字列として読むときは `si()`（`rstrip` 済み）を使ってください
- **深い再帰は避ける。** このライブラリのグラフ・木のスニペットはすべて非再帰です。自分で再帰 DFS を書く場合、PyPy では再帰が遅くなることがあります。その場合は次の行を `main()` の前に入れると改善することがあります（CPython では何もしません）

  ```python
  try:
      import pypyjit
      pypyjit.set_param("max_unroll_recursion=-1")
  except ImportError:
      pass
  ```

- **MOD を確認する。** `template.py` の `MOD` は 998244353 です。問題文が 10^9+7 なら書き換えてください。`Combination(n_max, mod)` のように引数で渡すスニペットもあります
- **出力が多いときはまとめて出す。** `print("\n".join(map(str, ans)))` のようにすると速くなります

## 3. 他のサイトで使う場合

| サイト | 使い方 |
|---|---|
| AtCoder / Codeforces / yukicoder / AOJ | 上と同じ。`template.py` に貼り付けて提出する。言語は PyPy があれば PyPy を選ぶ |
| LeetCode | `template.py` は使わない。スニペットを `class Solution:` の**上**に貼り付け、メソッドから呼び出す。手元で試すときは `lib/util/leetcode.py` で `[3, 9, 20, null, ...]` 形式の入力から木やリストを作れる |
| AOJ 等の入力形式が特殊な問題 | `examples/` に入力の読み方を含む解答例がある |

LeetCode での例:

```python
from collections import deque

def bfs(g, s):            # ← lib/graph/bfs.py を貼り付けた部分
    ...

class Solution:
    def networkDelayTime(self, times, n, k):
        ...
```

## 4. 手元で動作を確かめる

```bash
pip install pytest
python -m pytest -q
```

全スニペットに、素朴な解法と結果を比べるテストがあります。スニペットを改造したときは、テストが通ることを確認してから使ってください。
