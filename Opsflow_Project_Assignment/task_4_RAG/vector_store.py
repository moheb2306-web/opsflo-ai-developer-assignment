"""Step 4: save the chunks and their vectors in ChromaDB."""
from pathlib import Path

from langchain_chroma import Chroma

DB_FOLDER = str(Path(__file__).parent / "vector_db")


def build_vector_store(chunks, embedding_model):
    settings = {
        "collection_name": "maintenance_docs",
        "embedding_function": embedding_model,
        "persist_directory": DB_FOLDER,
        "collection_metadata": {"hnsw:space": "cosine"},
    }

    # Start fresh on every run, so edited files are picked up
    # and the same chunk is never stored twice.
    Chroma(**settings).delete_collection()

    store = Chroma(**settings)
    store.add_documents(chunks)
    return store
