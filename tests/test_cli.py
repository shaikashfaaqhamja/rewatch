from rewatch.cli import fmt_time, fmt_took

def test_fmt_time():
    assert fmt_time(65) == "1:05"
    assert fmt_time(3725) == "1:02:05"

def test_fmt_took():
    assert fmt_took(3.62) == "3.6s"
    assert fmt_took(223) == "3:43"