from src.rag.video_rag import search_video
from src.chains.test_generator import generate_test

def chatbot_router(query, pdf_chain, video_vectorstore, llm, memory):

    query_lower = query.lower()

    if "video" in query_lower:
        return search_video(video_vectorstore, query)

    elif "test" in query_lower:
        return generate_test(llm, memory)

    else:
        return pdf_chain.run(query)
