import json
from langchain.text_splitter import RecursiveCharacterTextSplitter
from config import CHUNK_SIZE, CHUNK_OVERLAP

def load_video_json(json_path):
    with open(json_path, "r", encoding="utf-8") as f:
        data = json.load(f)

    texts = []
    metadatas = []

    for item in data:
        texts.append(item["text"])
        metadatas.append({
            "id": item["id"],
            "url": item["url"],
            "timestamp": item["timestamp"]
        })

    splitter = RecursiveCharacterTextSplitter(
        chunk_size=CHUNK_SIZE,
        chunk_overlap=CHUNK_OVERLAP
    )

    return splitter.create_documents(texts, metadatas=metadatas)
