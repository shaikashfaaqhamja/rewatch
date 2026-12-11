import time
import typer

from rich.console import Console
from rich.table import Table

from rewatch.transcribe import transcribe
from rewatch.captions import group_words, write_srt
from rewatch.burn import burn
from rewatch.features import find_clips
from rewatch.auto import make_clips
from rewatch.checks import check_ffmpeg, check_input
from rewatch.cut import cut as cut_video

app = typer.Typer()
console = Console()



def fmt_time(seconds: float) -> str:
    seconds = int(seconds)
    hours, seconds = divmod(seconds, 3600)
    minutes, seconds = divmod(seconds, 60)
    if hours>0:
        return f"{hours}:{minutes:02}:{seconds:02}"
    else:
        return f"{minutes}:{seconds:02}"


def fmt_took(seconds: float) -> str:
    if seconds <60:
        return f"{seconds:.1f}s"
    else:
        return fmt_time(seconds)

@app.callback()
def main():
    """Turn long videos into short captioned clips, all on your own laptop."""

@app.command()
def cut(input_path: str, start: float, end: float, output_path: str):
    """Cut a part of a video into a clip that plays everywhere."""
    check_ffmpeg()
    check_input(input_path)
    cut_video(input_path, start, end, output_path)
    typer.echo(f"Saved clip to {output_path}")

@app.command()
def captions(input_path: str, output_path: str):
    """Listen to a clip and put captions on it."""
    check_ffmpeg()
    check_input(input_path)
    words = transcribe(input_path)
    lines = group_words(words)
    write_srt(lines, "captions.srt")
    burn(input_path, "captions.srt", output_path)
    typer.echo(f"Saved captions to {output_path}")

@app.command()
def auto(input_path: str = typer.Argument(help="The long video to clip"), out_dir: str = typer.Option("clips", help="Folder to save the clips in"), max_clips: int = typer.Option(10, help="Most clips to make"), max_length: int = typer.Option(60, help="Longest a clip can be, in seconds")):
    """Find the good moments in a long video and turn them into captioned clips."""
    check_ffmpeg()
    check_input(input_path)
    console.print(f"[bold]REWATCH[/bold] {input_path}")
    start = time.perf_counter()
    with console.status("Listening to the video and finding moments...") as status:
        clips, words = find_clips(input_path, max_clips, max_length)
        moment_word = "moment" if len(clips) == 1 else "moments"
        clip_word = "clip" if len(clips) == 1 else "clips"
    took = time.perf_counter() - start
    console.print(f"[green]\u2713[/green] Found {len(clips)} {moment_word} in {fmt_took(took)}")

    start = time.perf_counter()
    with console.status("Cutting clips and adding captions...") as status:
        for i in make_clips(input_path, clips, words, out_dir):
            status.update(f"Making clip {i}/{len(clips)}...")
    took = time.perf_counter() - start
    console.print(f"[green]\u2713[/green] Made {len(clips)} {clip_word} in {fmt_took(took)}")

    table = Table()

    table.add_column("#")
    table.add_column("Start")
    table.add_column("End")
    table.add_column("Length")
    for i, (clip_start, clip_end) in enumerate(clips, start=1):
        table.add_row(
            str(i),
            fmt_time(clip_start),
            fmt_time(clip_end),
            f"{clip_end - clip_start:.0f}s"
        )
    console.print(table)
    
    console.print(f"Saved {len(clips)} {clip_word} to {out_dir}/")
    



