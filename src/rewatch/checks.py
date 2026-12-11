import shutil
import typer
import subprocess
from rich.console import Console
from pathlib import Path

console = Console()

def check_ffmpeg() -> None:
    if shutil.which("ffmpeg") is None:
        console.print(f"[red]\u2717[/red] FFmpeg not found. Install it first (Mac: brew install ffmpeg-full)")
        raise typer.Exit(code=1)
    result = subprocess.run(["ffmpeg", "-hide_banner", "-filters"], capture_output=True, text=True)
    if "subtitles" not in result.stdout:
        console.print(f"[red]\u2717[/red] Your FFmpeg can't draw captions (it's missing libass). Mac: brew install ffmpeg-full")
        raise typer.Exit(code=1)

def check_input(path: str) -> None:
    if not Path(path).is_file():
        console.print(f"[red]\u2717[/red] Input file '{path}' not found.")
        raise typer.Exit(code=1)