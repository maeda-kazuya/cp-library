"""グリッド問題のユーティリティ

- DIR4 / DIR8: 4 近傍・8 近傍の (dy, dx)
- neighbors(y, x, h, w, dirs=DIR4): 範囲内の隣接マスを列挙
- read_grid(h): 標準入力から h 行の文字列グリッドを読む
- find_char(grid, c): 文字 c の最初の位置 (y, x)
- rotate90(grid): 時計回りに 90 度回転
- transpose(grid)
"""
import sys

DIR4 = ((1, 0), (-1, 0), (0, 1), (0, -1))
DIR8 = ((1, 0), (-1, 0), (0, 1), (0, -1), (1, 1), (1, -1), (-1, 1), (-1, -1))


def neighbors(y, x, h, w, dirs=DIR4):
    for dy, dx in dirs:
        ny, nx = y + dy, x + dx
        if 0 <= ny < h and 0 <= nx < w:
            yield ny, nx


def read_grid(h):
    return [sys.stdin.readline().rstrip("\n") for _ in range(h)]


def find_char(grid, c):
    for y, row in enumerate(grid):
        x = row.find(c) if isinstance(row, str) else (row.index(c) if c in row else -1)
        if x != -1:
            return y, x
    return None


def rotate90(grid):
    return ["".join(col) for col in zip(*grid[::-1])] if grid and isinstance(grid[0], str) \
        else [list(col) for col in zip(*grid[::-1])]


def transpose(grid):
    return ["".join(col) for col in zip(*grid)] if grid and isinstance(grid[0], str) \
        else [list(col) for col in zip(*grid)]
