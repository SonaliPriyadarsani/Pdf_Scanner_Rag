from rag.embeddings import create_embeddings
from rag.retriever import search_documents
from rag.prompt import create_prompt
from rag.llm import generate_answer


question = input("\nEnter your question: ")


question_embedding = create_embeddings([question])[0]


results = search_documents(
    question_embedding,
    top_k=3
)


context_parts = []

for document in results["documents"][0]:

    context_parts.append(document)


context = "\n\n".join(context_parts)


prompt = create_prompt(
    question,
    context
)


answer = generate_answer(prompt)


print("\n===== ANSWER =====")

print(answer)