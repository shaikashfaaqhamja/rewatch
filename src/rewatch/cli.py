import typer
from rewatch.transcribe import transcribe
from rewatch.captions import group_words, write_srt
from rewatch.burn import burn
from rewatch.features import find_clips
from rewatch.auto import make_clips
import time
from rich.console import Console


from rewatch.cut import cut as cut_video
app = typer.Typer()
console = Console()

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
    start = time.perf_counter()
    with console.status("Listening to the video and finding moments...") as status:
        clips, words = find_clips(input_path)
    took = time.perf_counter() - start
    console.print(f"[green]\u2713[/green] Found {len(clips)} moments in {took:.1f}s")

    start = time.perf_counter()
    with console.status("Cutting clips and adding captions...") as status:
        for i in make_clips(input_path, clips, words, out_dir):
            status.update(f"Making clip {i}/{len(clips)}...")
    took = time.perf_counter() - start
    console.print(f"[green]\u2713[/green] Made {len(clips)} clips in {took:.1f}s")
    
    console.print(f"Saved {len(clips)} clips to {out_dir}/")
    



