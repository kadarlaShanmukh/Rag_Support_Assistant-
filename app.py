import os
from ingestion import load_and_store

# Create DB if not exists
if not os.path.exists("db"):
    load_and_store("data/knowledge.pdf")

import streamlit as st
from retrieval import get_docs
from llm import generate_answer

st.set_page_config(page_title="RAG Support Assistant")

st.title("🤖 Customer Support Assistant")

query = st.text_input("Ask your question:")

if st.button("Submit"):
    if query:
        with st.spinner("Thinking..."):
            docs = get_docs(query)
            answer = generate_answer(query, docs)

        st.subheader("Answer:")
        st.write(answer)
    else:
        st.warning("Please enter a question.")