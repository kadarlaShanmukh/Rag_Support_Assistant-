from langchain_groq import ChatGroq

llm = ChatGroq(
    model_name="llama3-8b-8192",
    temperature=0
)


def generate_answer(query, docs):
    context = "\n".join([doc.page_content for doc in docs])

    prompt = f"""
You are a helpful customer support assistant.

Use ONLY the context below:
{context}

Question: {query}

If answer is not found, say: I don't know.
"""

    response = llm.invoke(prompt)
    return response.content