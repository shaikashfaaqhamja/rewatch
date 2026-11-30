import numpy as np
import heapq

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

def pick_top(windows, size, k=10):
    heap = [(-score, start) for start, score in enumerate(windows)]
    heapq.heapify(heap)
    picked = []
    while heap and len(picked) < k:
        neg_score, start = heapq.heappop(heap)
        if all(abs(start - p_start) >= size for p_start in picked):
            picked.append(start)
    return sorted([[s, s + size] for s in picked])