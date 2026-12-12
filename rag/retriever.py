import mysql.connector
import json
import numpy as np


def get_connection():

    connection = mysql.connector.connect(
        host="localhost",
        user="root",
        password="mysql",
        database="pdf_rag"
    )

    return connection


def cosine_similarity(vector1, vector2):

    vector1 = np.array(vector1)
    vector2 = np.array(vector2)

    similarity = np.dot(vector1, vector2) / (
        np.linalg.norm(vector1) * np.linalg.norm(vector2)
    )

    return similarity


def search_documents(query_embedding, top_k=3):

    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute(
        """
        SELECT id, page_number, chunk_text, embedding
        FROM pdf_chunks
        """
    )

    rows = cursor.fetchall()

    cursor.close()
    connection.close()

    results = []

    query_vector = query_embedding[0]

    for row in rows:

        chunk_id = row[0]
        page_number = row[1]
        chunk_text = row[2]

        stored_embedding = json.loads(row[3])

        similarity = cosine_similarity(
            query_vector,
            stored_embedding
        )

        results.append({
            "id": chunk_id,
            "page": page_number,
            "document": chunk_text,
            "similarity": similarity
        })

    results.sort(
        key=lambda x: x["similarity"],
        reverse=True
    )

    top_results = results[:top_k]

    return {
        "documents": [
            [result["document"] for result in top_results]
        ],
        "metadatas": [
            [
                {
                    "page": result["page"],
                    "similarity": result["similarity"]
                }
                for result in top_results
            ]
        ]
    }