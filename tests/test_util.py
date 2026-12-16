def test_leetcode_helpers(load):
    m = load("lib/util/leetcode.py")
    for values in ([], [1], [3, 9, 20, None, None, 15, 7], [1, None, 2, 3]):
        assert m.tree_to_list(m.build_tree(values)) == values
    assert m.linked_list_to_list(m.build_linked_list([1, 2, 3])) == [1, 2, 3]
    assert m.linked_list_to_list(m.build_linked_list([])) == []
