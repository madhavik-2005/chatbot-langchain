import gradio as gr
from langchain_community.llms import Ollama

from config import LLM_TYPE
from src.embeddings.embedding_model import get_embedding_model
from src.vectorstore.pdf_vectorstore import load_pdf_vectorstore
from src.vectorstore.video_vectorstore import load_video_vectorstore
from src.rag.pdf_rag import create_pdf_rag_chain
from src.memory.memory_manager import get_memory
from src.chains.router import chatbot_router

# Initialize Embeddings
embeddings = get_embedding_model()

# Load Vectorstores
pdf_vectorstore = load_pdf_vectorstore(embeddings)
video_vectorstore = load_video_vectorstore(embeddings)

# Create RAG Chain
pdf_chain = create_pdf_rag_chain(pdf_vectorstore)

# Memory
memory = get_memory()

# LLM
llm = Ollama(model="llama3")

def respond(message):
    return chatbot_router(
        message,
        pdf_chain,
        video_vectorstore,
        llm,
        memory
    )

demo = gr.Interface(
    fn=respond,
    inputs="text",
    outputs="text",
    title="LangChain Local Knowledge Base Chatbot"
)

if __name__ == "__main__":
    demo.launch()
