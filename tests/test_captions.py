from rewatch.captions import srt_time


def test_srt_time():
    assert srt_time(0) == "00:00:00,000"
    assert srt_time(61.5) == "00:01:01,500"
    assert srt_time(3725.25) == "01:02:05,250"