from rewatch.highlights import merge_intervals

def test_merge_intervals_overlap():
    assert merge_intervals([[1, 3], [2, 6], [8, 10]]) == [[1, 6], [8, 10]]

def test_touching_intervals():
    assert merge_intervals([[1, 3], [3, 5]]) == [[1, 5]]

def test_unsorted_input():
    assert merge_intervals([[8, 10], [1, 3]]) == [[1, 3], [8, 10]]

def test_no_overlap():
    assert merge_intervals([[1, 2], [5, 6]]) == [[1, 2], [5, 6]]