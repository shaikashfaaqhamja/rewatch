import json
from pathlib import Path

total = 0
intro_top5 = 0
peak_first10 = 0
peak_last10 = 0


for path in Path("data/heatmaps").glob("*.json"):
    data = json.load(open(path))
    if data["duration"] < 1200:
        continue
    values = [s["value"] for s in data["heatmap"]]
    total += 1

    # is the intro in the top 5?
    fifth_biggest = sorted(values, reverse=True)[4]
    if values[0] >= fifth_biggest:
        intro_top5 += 1

    # where is the biggest peak?
    peak = values.index(max(values))
    if peak < 10:
        peak_first10 += 1
    if peak > 89:
        peak_last10 += 1

print("videos:", total)
print(f"intro in top 5: {intro_top5 / total * 100:.0f}%")
print(f"biggest peak in first 10%: {peak_first10 / total * 100:.0f}%")
print(f"biggest peak in last 10%: {peak_last10 / total * 100:.0f}%")