import os

LLM_TYPE = "local"  # or "openai"

OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")

EMBEDDING_MODEL = "sentence-transformers/all-MiniLM-L6-v2"

CHUNK_SIZE = 1000
CHUNK_OVERLAP = 200

PDF_INDEX_PATH = "vectorstores/pdf_faiss_index"
VIDEO_INDEX_PATH = "vectorstores/video_faiss_index"
