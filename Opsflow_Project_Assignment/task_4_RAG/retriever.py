"""Step 5: find the chunks closest to the question."""


def retrieve_chunks(store, question, file_name=None, top_k=3):
    # Optional metadata filter: search inside one document only.
    search_filter = {"document_name": file_name} if file_name else None

    results = store.similarity_search_with_score(question, k=top_k, filter=search_filter)

    chunks = []
    for doc, distance in results:
        chunks.append({
            "text": doc.page_content,
            "source": doc.metadata["document_name"],
            # Chroma returns a distance (lower is better).
            # 1 - distance gives a similarity (higher is better).
            "score": round(1 - distance, 3),
        })
    return chunks
