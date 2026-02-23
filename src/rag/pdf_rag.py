from langchain.chains.retrieval_qa.base import RetrievalQA
from langchain_community.llms import Ollama
from config import LLM_TYPE

def create_pdf_rag_chain(vectorstore):

    llm = Ollama(model="tinyllama")


    retriever = vectorstore.as_retriever(
    search_type="similarity",
    search_kwargs={"k": 5}
    )

    qa_chain = RetrievalQA.from_chain_type(
        llm=llm,
        retriever=retriever,
        chain_type="stuff"
    )

    return qa_chain
