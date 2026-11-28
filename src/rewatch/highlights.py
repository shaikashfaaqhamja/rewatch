import numpy as np


def merge_intervals(intervals):
    intervals = sorted(intervals)
    merged = [intervals[0][:]]
    for start, end in intervals[1:]:
        last_end = merged[-1][1]
        if start <= last_end:
            merged[-1][1] = max(last_end, end)
        else:
            merged.append([start, end])
    return merged


def find_highlights(windows, size, keep=0.2):
    cutoff = np.quantile(windows, 1 - keep)
    hot = [[i, i + size] for i, s in enumerate(windows) if s >= cutoff]
    return merge_intervals(hot)