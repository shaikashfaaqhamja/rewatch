from faster_whisper import WhisperModel

from dataclasses import dataclass

import ctranslate2
import logging


@dataclass
class Word:
    text: str
    start: float
    end: float



def transcribe(path: str) -> list[Word]:
    ctranslate2.set_log_level(logging.ERROR)
    ctranslate2.set_random_seed(42)
    model = WhisperModel("tiny", device="cpu", compute_type="int8")
    segments, info = model.transcribe(path, word_timestamps=True)
    

    words = []

    for segment in segments:
        for word in segment.words:
            words.append(Word(word.word.strip(), float(round(word.start, 2)), float(round(word.end, 2))))
    
    return words

