from rewatch.highlights import merge_intervals, cap_length
from rewatch.transcribe import Word 

def test_merge_intervals_overlap():
    assert merge_intervals([[1, 3], [2, 6], [8, 10]]) == [[1, 6], [8, 10]]

def test_touching_intervals():
    assert merge_intervals([[1, 3], [3, 5]]) == [[1, 5]]

def test_unsorted_input():
    assert merge_intervals([[8, 10], [1, 3]]) == [[1, 3], [8, 10]]

def test_no_overlap():
    assert merge_intervals([[1, 2], [5, 6]]) == [[1, 2], [5, 6]]
    
def test_cap_length():
    words = [
        Word("Hi.", 0, 1),
        Word("This", 20, 21),
        Word("works.", 21, 50),
        Word("Bye.", 70, 80),
    ]
    assert cap_length(0, 30, words) == (0, 30)
    assert cap_length(0, 90, words, max_length=60) == (0, 50)
    no_end = [Word("hello", 0, 100)]
    assert cap_length(0, 100, no_end, max_length=60) == (0, 60)