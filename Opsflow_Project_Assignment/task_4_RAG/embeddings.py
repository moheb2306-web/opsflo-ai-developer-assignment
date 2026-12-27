"""Step 3: turn text into numbers (vectors).

Text with similar meaning gets similar vectors. The same model must be used
for the documents and for the question, otherwise they can't be compared.
This model runs on your own computer and is free.
"""

from sentence_transformers import SentenceTransformer

class LocalEmbeddings:
    def __init__(self):
        self.model = SentenceTransformer("sentence-transformers/all-MiniLM-L6-v2")

    def embed_documents(self, texts):
        return self.model.encode(
            texts,
            convert_to_numpy=True,
            normalize_embeddings=True,
        ).tolist()

    def embed_query(self, text):
        return self.model.encode(
            text,
            convert_to_numpy=True,
            normalize_embeddings=True,
        ).tolist()

def get_embedding_model():
    return LocalEmbeddings()