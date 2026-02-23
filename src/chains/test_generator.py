def generate_test(llm, memory):

    history = memory.load_memory_variables({})

    prompt = f"""
    Based on this conversation history:
    {history}

    Generate 5 test questions.
    """

    return llm.predict(prompt)
