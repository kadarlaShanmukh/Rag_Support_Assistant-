from langchain_community.vectorstores import Chroma
from langchain_community.embeddings import HuggingFaceEmbeddings

embedding = HuggingFaceEmbeddings(
    model_name="all-MiniLM-L6-v2"
)

db = Chroma(
    persist_directory="db",
    embedding_function=embedding
)

retriever = db.as_retriever(search_kwargs={"k": 3})


def get_docs(query):
    return retriever.get_relevant_documents(query)