"""Step 2: cut long documents into small pieces."""
from langchain_text_splitters import RecursiveCharacterTextSplitter


def split_documents(documents):
    splitter = RecursiveCharacterTextSplitter(
        chunk_size=400,    # maximum characters in one chunk
        chunk_overlap=50,  # repeated text, so ideas are not cut in half
    )
    return splitter.split_documents(documents)
