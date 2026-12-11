# rewatch

![tests](https://github.com/shaikashfaaqhamja/rewatch/actions/workflows/tests.yml/badge.svg)

You give rewatch a long video, it gives you short clips with captions. Everything runs on your own laptop. No API keys, no uploading your videos anywhere, no paying per clip.

I'm building this from scratch to learn, and I keep changing things based on what I see when I actually use it. This is v0.3.0.

![rewatch demo](https://raw.githubusercontent.com/shaikashfaaqhamja/rewatch/main/docs/demo.gif)

The clip above was picked and captioned by rewatch from NASA's Houston We Have a Podcast, episode 6 (astronaut Jack Fischer talking from the space station). NASA content, used with credit, not endorsed by NASA.

## What it can do right now

It finds the good moments in a long video by itself. Every moment becomes its own clip, with captions already on it. You decide how many clips you want and how long each one can be.

You also don't have to sit there wondering if it's stuck. The terminal shows what it's doing, how long each step took, which clip it's making, and a table of all the clips at the end. This is a real run on a 2 hr 12 min podcast:

```text
$ rewatch auto episode.mp4 --max-clips 3 --max-length 30
REWATCH episode.mp4
✓ Found 3 moments in 3:43
✓ Made 3 clips in 16.8s
┏━━━┳━━━━━━━━━┳━━━━━━━━━┳━━━━━━━━┓
┃ # ┃ Start   ┃ End     ┃ Length ┃
┡━━━╇━━━━━━━━━╇━━━━━━━━━╇━━━━━━━━┩
│ 1 │ 0:25    │ 0:51    │ 26s    │
│ 2 │ 1:26:10 │ 1:26:40 │ 29s    │
│ 3 │ 2:11:48 │ 2:12:18 │ 29s    │
└───┴─────────┴─────────┴────────┘
Saved 3 clips to clips/
```

You can still cut a clip by hand, or put captions on a clip you already have.

## How it picks the moments (for now)

There's no AI chatbot in here. For now it's just rules I wrote, and I kept tweaking them by watching what came out:

1. Check how loud every second is, and how fast people are talking.
2. Slide a 30 second window over the whole video and score each one.
3. Keep the top windows that don't overlap, as many as you asked for.
4. Move the edges so the clip starts where a sentence starts and ends where one ends. Clips starting in the middle of a word look bad.
5. If someone asked a question right before the moment, start the clip from the question. I added this because it kept cutting off the host's question and only showing the answer lol.
6. Merge clips that overlap, and if one goes over your max length, cut it back to the last full sentence.

One thing I noticed while testing: it really likes intros and outros. Look at the run above, 2 of the 3 clips are the start and the end of the podcast. Those parts are usually loud and energetic, so the rules score them high. That's the biggest weakness right now, and a big reason I want to train a model instead of only using rules.

## What's next

I want to train a model on what people actually rewatch on YouTube, using the "Most Replayed" graph. Then I can check if it does better than these rules, and better than just asking a chatbot.

After that: a vertical crop that follows whoever is talking, and proper Hindi and Telugu captions. The tiny Whisper model I'm using messes up Hinglish a lot right now.

## Before you install

You need Python 3.11 or newer, and FFmpeg.

rewatch checks your FFmpeg before it starts. If it's missing, or it can't draw captions, it tells you what to install instead of crashing halfway through.

On a Mac, the normal `brew install ffmpeg` can't draw captions because it doesn't come with a library called libass (took me a while to figure this out). Install `ffmpeg-full` instead:

```bash
brew install ffmpeg-full
brew unlink ffmpeg
brew link --force ffmpeg-full
```

## Install

```bash
pip install rewatchx
```

It's `rewatchx` because someone already took `rewatch` on PyPI. The command is still just `rewatch`.

Or from source:

```bash
git clone https://github.com/shaikashfaaqhamja/rewatch.git
cd rewatch
python3 -m venv .venv
source .venv/bin/activate
pip install -e .
```

## How to use it

Let it find the moments and make the clips:

```bash
rewatch auto episode.mp4
```

Pick how many clips you want and how long each one can be (in seconds), like 5 clips of 30 seconds for Shorts:

```bash
rewatch auto episode.mp4 --max-clips 5 --max-length 30
```

Clips go into a folder called `clips`. Want a different one? Add `--out-dir my_clips`. Run `rewatch auto --help` to see every option explained.

You get 3 files for every moment: `clip_1.mp4` is the plain cut, `clip_1.srt` has the captions, and `clip_1_burned.mp4` is the one with captions on it (the one you'd actually post).

Cut 30 seconds yourself, starting at 1:30:

```bash
rewatch cut episode.mp4 90 120 clip.mp4
```

Put captions on a clip:

```bash
rewatch captions clip.mp4 clip_captioned.mp4
```

The first run downloads the Whisper model, so give it a minute. `auto` on a long video takes a few minutes because it has to listen to the whole thing.

## Running the tests

If you want to change things yourself, install the dev stuff and run the tests:

```bash
pip install -e ".[dev]"
pytest
```

The tests also run on GitHub Actions every time I push. That's what the badge at the top shows.

## What happens inside

FFmpeg cuts the clip and turns it into H.264 video with AAC audio, because that plays everywhere. faster-whisper listens to the video and gives back every word with the exact time it was said.

In `auto`, it listens to the full video only once, and each clip reuses those words with the times shifted so they start from zero.

I group the words into lines of up to 5 words, and a line also ends wherever a sentence ends. The lines go into an SRT file and FFmpeg draws them onto the video.

## License

MIT, use it however you want. See [LICENSE](LICENSE).