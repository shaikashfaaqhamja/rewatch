import json
import subprocess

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
    }
    
if __name__ == "__main__":
    info = fetch_info("ytsearch1:Raj Shamani Diljit Dosanjh Figuring Out")
    small = keep_useful(info)
    print(small["title"], len(small["heatmap"]))