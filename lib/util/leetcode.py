"""LeetCode のローカル実行用ヘルパー

LeetCode の入力表記（レベル順・None 埋め）と TreeNode / ListNode を相互変換する。

使用例:
    root = build_tree([3, 9, 20, None, None, 15, 7])
    tree_to_list(root)          # [3, 9, 20, None, None, 15, 7]
    head = build_linked_list([1, 2, 3])
    linked_list_to_list(head)   # [1, 2, 3]
"""
from collections import deque


class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next


def build_tree(values):
    if not values or values[0] is None:
        return None
    root = TreeNode(values[0])
    q = deque([root])
    i = 1
    while q and i < len(values):
        node = q.popleft()
        if i < len(values) and values[i] is not None:
            node.left = TreeNode(values[i])
            q.append(node.left)
        i += 1
        if i < len(values) and values[i] is not None:
            node.right = TreeNode(values[i])
            q.append(node.right)
        i += 1
    return root


def tree_to_list(root):
    res = []
    q = deque([root])
    while q:
        node = q.popleft()
        if node is None:
            res.append(None)
        else:
            res.append(node.val)
            q.append(node.left)
            q.append(node.right)
    while res and res[-1] is None:
        res.pop()
    return res


def build_linked_list(values):
    head = None
    for v in reversed(values):
        head = ListNode(v, head)
    return head


def linked_list_to_list(head):
    res = []
    while head:
        res.append(head.val)
        head = head.next
    return res
