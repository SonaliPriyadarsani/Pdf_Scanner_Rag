from langchain_text_splitters import RecursiveCharacterTextSplitter


def create_chunks(documents):

    text_splitter = RecursiveCharacterTextSplitter(
        chunk_size=500,
        chunk_overlap=50
    )

    chunks = []

    for i in documents:

        text_chunks = text_splitter.split_text(
            i["text"]
        )

        for chunk in text_chunks:
            chunks.append({
                "page": i["page"],
                "text": chunk
            })

    return chunks