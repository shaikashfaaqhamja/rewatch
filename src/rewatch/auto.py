from rewatch.cut import cut
from rewatch.transcribe import Word
from rewatch.captions import group_words, write_srt
from rewatch.burn import burn
from pathlib import Path
from collections.abc import Iterator

def make_clips(path: str, clips: list[list[float]], words: list[Word], out_dir: str) -> Iterator[int]:
    Path(out_dir).mkdir(exist_ok=True)
    for i, (start, end) in enumerate(clips, start=1):
        #print(i, start, end)
        yield i
        cut(path, start, end, f"{out_dir}/clip_{i}.mp4")
        clip_words = []
        for word in words:
            if word.start >= end:
                break
            if word.end <= start:
                continue
            clip_words.append(Word(
                text=word.text,
                start=max(word.start, start) - start,
                end=min(word.end, end) - start
            ))
        grouped = group_words(clip_words)
        write_srt(grouped, f"{out_dir}/clip_{i}.srt")
        burn(f"{out_dir}/clip_{i}.mp4", f"{out_dir}/clip_{i}.srt", f"{out_dir}/clip_{i}_burned.mp4")
