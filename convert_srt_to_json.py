import os
import json

def parse_srt(srt_path):
    entries = []

    with open(srt_path, "r", encoding="utf-8") as f:
        content = f.read().split("\n\n")

    for block in content:
        lines = block.split("\n")
        if len(lines) >= 3:
            timestamp_line = lines[1]
            text = " ".join(lines[2:])
            start_time = timestamp_line.split(" --> ")[0]

            entries.append({
                "id": "video1",
                "text": text,
                "url": "data/videos/video1.mp4",
                "timestamp": start_time.replace(",", ".")
            })

    return entries


srt_path = "data/subtitles/video1.srt"
output_path = "data/processed/videos.json"

data = parse_srt(srt_path)

with open(output_path, "w", encoding="utf-8") as f:
    json.dump(data, f, indent=4)

print("videos.json created successfully ✅")
