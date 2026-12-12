def create_prompt(question, context):

    prompt = f"""
You are a helpful assistant answering questions based on the provided document.

Use ONLY the information available in the context below.

Write a clear, detailed, and meaningful answer to the question.
Give the answer in a natural paragraph format.
Do not use bullet points, numbered lists, headings, page numbers, or source references.
Explain the topic properly instead of giving only a short definition.

Your answer should generally be around 8 to 12 lines when the available context contains enough information.
If the context does not contain enough information to answer the question, say:
"The answer was not found in the document."

Context:
{context}

Question:
{question}

Answer:
"""

    return prompt