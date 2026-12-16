# cp-library

AtCoder / LeetCode 用の Python 競技プログラミングライブラリ。

## 使い方

- `lib/` の各ファイルは **自己完結したスニペット**。必要なファイルの中身をそのまま提出コードに貼り付けて使う。
- AtCoder では `template.py` をコピーして `main()` に解答を書く。
- LeetCode では `class Solution` の外（上）に関数・クラスを貼り付ける。

## スニペットの規約

1. 標準ライブラリ以外に依存しない（他のスニペットも import しない）
2. トップレベルは定義のみ。動作例は docstring か `if __name__ == "__main__":` に書く
3. 先頭 docstring に「概要・計算量・使用例・関連問題」を書く
4. 問題固有の解答コードは `examples/` に置く
5. PyPy で速い書き方を優先する（深い再帰を避ける）

## ディレクトリ構成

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
| `tests/` | pytest によるテスト |

## テスト

```bash
pip install pytest
python -m pytest -q
```

GitHub Actions で CPython 3.11 と PyPy 3.10 の両方で実行する。
