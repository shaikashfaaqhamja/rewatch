import json
import subprocess
from pathlib import Path
import time
from datetime import datetime, timedelta

def fetch_info(query):
    result = subprocess.run(["yt-dlp", "--skip-download", "-j", query], capture_output=True, text=True, check=True)
    return json.loads(result.stdout)

def keep_useful(info):
    return {
        "id": info.get("id"),
        "title": info.get("title"),
        "duration": info.get("duration"),
        "view_count": info.get("view_count"),
        "heatmap": info.get("heatmap"),
        "upload_date": info.get("upload_date"),
        "channel": info.get("channel")
    }

def is_old(upload_date):
    date = datetime.strptime(upload_date, "%Y%m%d")
    if date < datetime.now() - timedelta(days=14):
        return True
    return False

def save(small):
    if small["heatmap"] is None:
        if is_old(small["upload_date"]):
            print("Old video, skipping:", small["title"])
            mark_skipped(small["id"])
            return
        else:
            print("New video, but no heatmap found:", small["title"])
            return
        
    Path("data/heatmaps").mkdir(exist_ok=True)
    path = f"data/heatmaps/{small['id']}.json"
    with open(path, "w") as f:
        json.dump(small, f , indent=2)
    print("Saved heatmap for video:", small["title"], "at", path)

def already_done(video_id):
    if Path(f"data/heatmaps/{video_id}.json").exists():
        print("Heatmap already exists for video:", video_id)
        return True
    skip_file = Path("data/no_heatmap.txt")
    if skip_file.exists() and video_id in skip_file.read_text().split():
        print("No heatmap last time, skipping:", video_id)
        return True
    return False

def mark_skipped(video_id):
    with open("data/no_heatmap.txt", "a") as f:
        f.write(video_id + "\n")


def collect(video_ids):
    for video_id in video_ids:
        if already_done(video_id):
            continue
        try:
            info = fetch_info("https://www.youtube.com/watch?v=" + video_id)
        except subprocess.CalledProcessError:
            print("Couldnt fetch, skipping:", video_id)
            continue

        small = keep_useful(info)
        save(small)
        time.sleep(2)
    
def channel_video_ids(channel_url, limit):
    result = subprocess.run(["yt-dlp","--flat-playlist", "--print", "id", "--playlist-end", str(limit), channel_url], capture_output=True, text=True, check=True)
    return result.stdout.strip().split()



if __name__ == "__main__":
    channels = Path("data/channels.txt").read_text().split()
    for channel in channels:
        print("Channel:", channel)
        try:
            ids = channel_video_ids(channel, 20)
        except subprocess.CalledProcessError:
            print("Couldn't read channel, skipping:", channel)
            continue
        collect(ids)