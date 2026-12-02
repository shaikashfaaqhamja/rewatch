import typer
from rewatch.transcribe import transcribe
from rewatch.captions import group_words, write_srt
from rewatch.burn import burn
from rewatch.features import find_clips
from rewatch.auto import make_clips


from rewatch.cut import cut as cut_video
app = typer.Typer()

@app.callback()
def main():
    """Turn long videos into short captioned clips, all on your own laptop."""

@app.command()
def cut(input_path: str, start: float, end: float, output_path: str):
    """Cut a part of a video into a clip that plays everywhere."""
    cut_video(input_path, start, end, output_path)
    typer.echo(f"Saved clip to {output_path}")

@app.command()
def captions(input_path: str, output_path: str):
    """Listen to a clip and put captions on it."""
    words = transcribe(input_path)
    lines = group_words(words)
    write_srt(lines, "captions.srt")
    burn(input_path, "captions.srt", output_path)
    typer.echo(f"Saved captions to {output_path}")

@app.command()
def auto(input_path: str, out_dir: str = "clips"):
    """Find the good moments in a long video and turn them into captioned clips."""
    clips, words = find_clips(input_path)
    make_clips(input_path, clips, words, out_dir)
    typer.echo(f"Saved clips {len(clips)} to {out_dir}")
    



