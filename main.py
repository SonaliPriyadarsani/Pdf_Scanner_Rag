from fastapi import FastAPI
from rag.qa import answer_question


app = FastAPI(
    title="PDF RAG Question Answering API",
    description="API for asking questions about a PDF using RAG",
    version="1.0.0"
)


@app.get("/")
def home():

    return {
        "message": "PDF RAG API is running"
    }


@app.get("/ask")
def ask_question(question: str):

    answer = answer_question(question)

    return {
        "question": question,
        "answer": answer
    }