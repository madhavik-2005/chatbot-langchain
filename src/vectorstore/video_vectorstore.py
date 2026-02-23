from langchain_community.vectorstores import FAISS

from config import VIDEO_INDEX_PATH

def create_video_vectorstore(docs, embeddings):
    vectorstore = FAISS.from_documents(docs, embeddings)
    vectorstore.save_local(VIDEO_INDEX_PATH)
    return vectorstore

def load_video_vectorstore(embeddings):
    return FAISS.load_local(
        VIDEO_INDEX_PATH,
        embeddings,
        allow_dangerous_deserialization=True
    )

