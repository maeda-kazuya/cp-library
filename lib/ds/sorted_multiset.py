"""SortedMultiset（平方分割による順序付き多重集合）

C++ の std::multiset 相当。要素数 N に対して各操作 O(√N)（実用上十分速い）。
バケット（ソート済みリスト）のリストで管理し、大きくなったバケットは分割する。

- add(x) / discard(x)（1 個削除, 削除できたら True）
- count(x), x in s, len(s), s[i]（i 番目に小さい要素, 負の添字可）
- index(x): x 未満の要素数, index_right(x): x 以下の要素数
- lt(x) / le(x) / gt(x) / ge(x): 条件を満たす最大・最小の要素（なければ None）
- pop(i=-1)

使用例:
    s = SortedMultiset([3, 1, 4, 1])
    s.add(5); s[0]  # 1
    s.ge(2)         # 3
"""
from bisect import bisect_left, bisect_right, insort


class SortedMultiset:
    BUCKET_MAX = 1000

    def __init__(self, a=()):
        a = sorted(a)
        self.size = len(a)
        b = self.BUCKET_MAX // 2
        self.a = [a[i : i + b] for i in range(0, len(a), b)]

    def __len__(self):
        return self.size

    def __iter__(self):
        for bucket in self.a:
            yield from bucket

    def _bucket(self, x):
        for i, bucket in enumerate(self.a):
            if x <= bucket[-1]:
                return i
        return len(self.a) - 1

    def __contains__(self, x):
        if self.size == 0:
            return False
        bucket = self.a[self._bucket(x)]
        i = bisect_left(bucket, x)
        return i != len(bucket) and bucket[i] == x

    def count(self, x):
        return self.index_right(x) - self.index(x)

    def add(self, x):
        if self.size == 0:
            self.a = [[x]]
            self.size = 1
            return
        i = self._bucket(x)
        bucket = self.a[i]
        insort(bucket, x)
        self.size += 1
        if len(bucket) > self.BUCKET_MAX:
            half = len(bucket) // 2
            self.a[i : i + 1] = [bucket[:half], bucket[half:]]

    def _pop_at(self, i, j):
        x = self.a[i].pop(j)
        self.size -= 1
        if not self.a[i]:
            del self.a[i]
        return x

    def discard(self, x):
        if self.size == 0:
            return False
        i = self._bucket(x)
        bucket = self.a[i]
        j = bisect_left(bucket, x)
        if j == len(bucket) or bucket[j] != x:
            return False
        self._pop_at(i, j)
        return True

    def __getitem__(self, k):
        if k < 0:
            k += self.size
        if not 0 <= k < self.size:
            raise IndexError
        for bucket in self.a:
            if k < len(bucket):
                return bucket[k]
            k -= len(bucket)

    def pop(self, k=-1):
        if k < 0:
            k += self.size
        if not 0 <= k < self.size:
            raise IndexError
        for i, bucket in enumerate(self.a):
            if k < len(bucket):
                return self._pop_at(i, k)
            k -= len(bucket)

    def index(self, x):
        res = 0
        for bucket in self.a:
            if bucket[-1] >= x:
                return res + bisect_left(bucket, x)
            res += len(bucket)
        return res

    def index_right(self, x):
        res = 0
        for bucket in self.a:
            if bucket[-1] > x:
                return res + bisect_right(bucket, x)
            res += len(bucket)
        return res

    def lt(self, x):
        i = self.index(x)
        return self[i - 1] if i > 0 else None

    def le(self, x):
        i = self.index_right(x)
        return self[i - 1] if i > 0 else None

    def gt(self, x):
        i = self.index_right(x)
        return self[i] if i < self.size else None

    def ge(self, x):
        i = self.index(x)
        return self[i] if i < self.size else None
