import json, time, subprocess
from pathlib import Path
from collect import fetch_info, keep_useful, save

for file in Path("data/heatmaps").glob("*.json"):
    with open(file, "r", encoding="utf-8") as f:
        data = json.load(f)

    if "channel" in data:
        continue

    print("Refreshing:", data["id"])

    try:
        info = fetch_info("https://www.youtube.com/watch?v=" + data["id"])
    except subprocess.CalledProcessError:
        continue

    small = keep_useful(info)

    save(small)

    time.sleep(2)
