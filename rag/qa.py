from rag.embeddings import create_embeddings
from rag.retriever import search_documents
from rag.prompt import create_prompt
from rag.llm import generate_answer


def answer_question(question):

    question_embedding = create_embeddings([question])

    results = search_documents(
        question_embedding,
        top_k=5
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

    return answer