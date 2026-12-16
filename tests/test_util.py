def test_leetcode_helpers(load):
    m = load("lib/util/leetcode.py")
    for values in ([], [1], [3, 9, 20, None, None, 15, 7], [1, None, 2, 3]):
        assert m.tree_to_list(m.build_tree(values)) == values
    assert m.linked_list_to_list(m.build_linked_list([1, 2, 3])) == [1, 2, 3]
    assert m.linked_list_to_list(m.build_linked_list([])) == []


def test_grid(load):
    m = load("lib/util/grid.py")
    assert sorted(m.neighbors(0, 0, 2, 2)) == [(0, 1), (1, 0)]
    assert len(list(m.neighbors(1, 1, 3, 3, m.DIR8))) == 8
    g = ["ab", "cd"]
    assert m.rotate90(g) == ["ca", "db"]
    assert m.transpose(g) == ["ac", "bd"]
    assert m.find_char(g, "d") == (1, 1) and m.find_char(g, "z") is None
    assert m.rotate90([[1, 2], [3, 4]]) == [[3, 1], [4, 2]]
