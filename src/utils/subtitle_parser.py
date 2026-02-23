import json

def convert_srt_to_json(output_path):
    # Basic example
    data = [
        {
            "id": "chapter1",
            "text": "Today I explain workflow.",
            "url": "video1.mp4",
            "timestamp": "00:02:10"
        }
    ]

    with open(output_path, "w") as f:
        json.dump(data, f, indent=4)
