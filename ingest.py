from rag.document_loader import load_pdf
from rag.chunking import create_chunks
from rag.embeddings import create_embeddings
from rag.vector_store import store_chunks


pdf_path = "documents/PYTHON.pdf"


print("Starting PDF Loading")


documents = load_pdf(pdf_path)

print(f"Pages loaded: {len(documents)}")


chunks = create_chunks(documents)

print(f"Chunks created: {len(chunks)}")


texts = [chunk["text"] for chunk in chunks]


embeddings = create_embeddings(texts)

print(f"Embeddings created: {len(embeddings)}")


store_chunks(chunks, embeddings)


print("PDF Scanning completed.")