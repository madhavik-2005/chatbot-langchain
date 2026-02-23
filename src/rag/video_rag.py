def search_video(vectorstore, query):
    results = vectorstore.similarity_search(query, k=1)

    if results:
        metadata = results[0].metadata
        return f"""
🎬 Video Found:
File: {metadata['url']}
Time: {metadata['timestamp']}
"""
    return "No relevant video found."
