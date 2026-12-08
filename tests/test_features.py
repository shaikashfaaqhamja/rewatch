from rewatch.features import window_scores

def test_window_scores():
    scores = [1, 2, 3, 4]
    size = 2
    assert window_scores(scores, size) == [3, 5, 7]