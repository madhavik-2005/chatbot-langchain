from langchain_community.vectorstores import FAISS

from config import PDF_INDEX_PATH

def create_pdf_vectorstore(docs, embeddings):
    vectorstore = FAISS.from_documents(docs, embeddings)
    vectorstore.save_local(PDF_INDEX_PATH)
    return vectorstore

def load_pdf_vectorstore(embeddings):
    return FAISS.load_local(PDF_INDEX_PATH, embeddings, allow_dangerous_deserialization=True)
