from retrieval import get_docs
from llm import generate_answer

query = input("Ask: ")

docs = get_docs(query)
answer = generate_answer(query, docs)

print("\nAnswer:\n", answer)