from rewatch.transcribe import Word
import heapq

def merge_intervals(intervals: list[list[float]]) -> list[list[float]]:
    intervals = sorted(intervals)
    merged = [intervals[0][:]]
    for start, end in intervals[1:]:
        last_end = merged[-1][1]
        if start <= last_end:
            merged[-1][1] = max(last_end, end)
        else:
            merged.append([start, end])
    return merged


# def find_highlights(windows, size, keep=0.2):
#     cutoff = np.quantile(windows, 1 - keep)
#     hot = [[i, i + size] for i, s in enumerate(windows) if s >= cutoff]
#     return merge_intervals(hot)

def pick_top(windows: list[float], size: int, k: int=10) -> list[list[int]]:
    heap = [(-score, start) for start, score in enumerate(windows)]
    heapq.heapify(heap)
    picked = []
    while heap and len(picked) < k:
        neg_score, start = heapq.heappop(heap)
        if all(abs(start - p_start) >= size for p_start in picked):
            picked.append(start)
    return sorted([[s, s + size] for s in picked])

def snap_to_sentences(start: float, end: float, words: list[Word], max_shift: float=15) -> tuple[float, float]:
    ends = (".", "?", "!")
    sentence_starts = [words[0].start] + [
        words[i].start for i in range(1, len(words))
        if words[i - 1].text.endswith(ends)
    ]
    sentence_ends = [w.end for w in words if w.text.endswith(ends)]
    new_start = max([s for s in sentence_starts if start - max_shift <= s <= start], default=start)
    new_end = min([e for e in sentence_ends if end <= e <= end + max_shift], default=end)
    return new_start, new_end

def find_question_start(start: float, words: list[Word], max_back: float=30) -> float:
    ends = (".", "?", "!")
    for i in range(len(words) - 1, -1, -1):
        w = words[i]
        if w.end > start:
            continue
        if start - w.end > max_back:
            break
        if w.text.endswith("?"):
            j = i
            while j > 0 and not words[j - 1].text.endswith(ends):
                j -= 1
            return words[j].start
    return start



def cap_length(start: float, end: float, words: list[Word], max_length: float=60) -> tuple[float, float]:
    if end - start <= max_length:
        return start, end
    limit = start + max_length
    ends = [
        w.end for w in words
        if w.text.endswith((".", "?", "!")) and start < w.end <= limit 
    ]
    return start, max(ends, default=limit)
