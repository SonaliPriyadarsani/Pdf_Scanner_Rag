import mysql.connector
import json


def get_connection():

    connection = mysql.connector.connect(
        host="localhost",
        user="root",
        password="mysql",
        database="pdf_rag"
    )

    return connection


def store_chunks(chunks, embeddings):

    connection = get_connection()
    cursor = connection.cursor()

    document_name = "PYTHON.pdf"

    new_chunks = 0

    for i, chunk in enumerate(chunks):

        page_number = chunk["page"]
        chunk_text = chunk["text"]

        embedding = embeddings[i].tolist()

        cursor.execute(
            """
            SELECT id
            FROM pdf_chunks
            WHERE document_name = %s
            AND page_number = %s
            AND chunk_text = %s
            """,
            (
                document_name,
                page_number,
                chunk_text
            )
        )

        existing = cursor.fetchone()

        if existing:
            continue

        cursor.execute(
            """
            INSERT INTO pdf_chunks
            (
                document_name,
                page_number,
                chunk_text,
                embedding
            )
            VALUES (%s, %s, %s, %s)
            """,
            (
                document_name,
                page_number,
                chunk_text,
                json.dumps(embedding)
            )
        )

        new_chunks += 1

    connection.commit()

    cursor.close()
    connection.close()

    if new_chunks == 0:

        print("All chunks are already stored.")

    else:

        print(f"{new_chunks} new chunks stored successfully in MySQL.")